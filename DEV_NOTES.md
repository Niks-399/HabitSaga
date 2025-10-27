# Development Notes & Decisions

## Project Overview
HabitSaga is a production-ready RPG habit tracker built for the Indian market with global expansion capabilities. This document outlines key architectural decisions, security considerations, and implementation notes.

## Technology Stack Rationale

### Android (Kotlin + Jetpack Compose)
**Decision:** Pure Android (not Flutter/React Native)
**Rationale:** 
- Better performance for gaming-like UI (animations, transitions)
- Native Material 3 theming support
- Superior offline-first capabilities with Room + SQLCipher
- Indian market is 85%+ Android, iOS can be Phase 2

**Key Libraries:**
- **Room + SQLCipher:** End-to-end encryption at rest for user privacy
- **WorkManager:** Reliable background sync even in battery optimization
- **Retrofit + OkHttp:** Robust networking with retry policies
- **Hilt:** Compile-time DI for better performance than Dagger

### Backend (NestJS + TypeScript + Prisma)
**Decision:** NestJS over Express/Fastify
**Rationale:**
- Built-in DI container and modular architecture
- Excellent TypeScript integration (type safety across layers)
- Built-in OpenAPI/Swagger generation
- Decorator-based auth guards and validation

**Database Choice:** PostgreSQL over MySQL/MongoDB
- Better JSON support for quest conditions and item metadata
- Superior full-text search for habit/quest names
- Strong ACID guarantees for financial transactions
- Excellent scaling with read replicas

### Infrastructure (AWS over GCP)
**Decision:** AWS with Indian data residency
**Rationale:**
- AWS Mumbai region (ap-south-1) for data compliance
- Superior managed services (RDS, ElastiCache, ALB)
- Better Terraform provider maturity
- Lower egress costs for Indian users

## Security Implementation

### Encryption Strategy
1. **At-Rest:** SQLCipher for Android local DB with 256-bit AES
2. **In-Transit:** TLS 1.3 everywhere, certificate pinning in mobile
3. **API Security:** JWT access (15min) + refresh (7 days) tokens
4. **Password Storage:** bcrypt with 12 rounds (balance security vs performance)

### Input Validation
- **Backend:** class-validator decorators on all DTOs
- **Android:** Form validation with immediate feedback
- **SQL Injection:** Prisma ORM provides built-in protection
- **XSS:** React escape by default, DOMPurify for admin HTML

### Rate Limiting Strategy
```
- Authentication: 5 attempts/5min per IP
- API calls: 100 requests/min per user (burst: 150)
- Habit completion: 50/hour per user (prevent gaming)
- Sync operations: 10/min per device
```

## Offline-First Architecture

### Conflict Resolution Strategy
**Algorithm:** Deterministic Last-Writer-Wins with operational transforms

```typescript
interface ConflictResolution {
  strategy: 'last_write_wins' | 'operational_transform' | 'manual_merge'
  field_merging: {
    // Simple fields: LWW based on updated_at
    name: 'last_write_wins'
    description: 'last_write_wins'
    
    // Numeric fields: Operational transform (delta application)
    streak_count: 'operational_transform'
    xp_points: 'operational_transform'
    
    // Lists: Append-only with deduplication
    quest_progress: 'append_merge'
  }
}
```

**Sync Frequency:**
- Foreground: Immediate on network availability
- Background: Every 15 minutes via WorkManager
- Force sync: Pull-to-refresh gesture

## RPG Mechanics Design

### XP Calculation Formula
```kotlin
fun calculateXP(habitDifficulty: Difficulty, streakBonus: Int): Int {
    val baseXP = when(habitDifficulty) {
        Difficulty.EASY -> 10
        Difficulty.MEDIUM -> 25 
        Difficulty.HARD -> 50
        Difficulty.EXTREME -> 100
    }
    
    val streakMultiplier = min(1.0 + (streakBonus * 0.1), 3.0) // Cap at 3x
    return (baseXP * streakMultiplier).toInt()
}
```

### Level Progression Curve
- **Formula:** `xp_required = 100 * (level^1.5)` (smoother than quadratic)
- **Level Cap:** 100 (prevents number inflation)
- **Prestige System:** Reset to level 1 with cosmetic badges after level 100

### Item Rarity Distribution
```
Common: 60% (gray) - basic cosmetics
Uncommon: 25% (green) - color variants  
Rare: 10% (blue) - animated effects
Epic: 4% (purple) - particle effects
Legendary: 1% (orange) - full animations + stats
```

## Performance Optimizations

### Database Optimizations
1. **Indexes:**
   - `habits(user_id, created_at)` for dashboard queries
   - `habit_instances(habit_id, completed_at)` for streak calculation
   - `users(email)` unique index for login
   
2. **Query Patterns:**
   - Batch habit completions in single transaction
   - Paginated leaderboards with Redis sorted sets
   - Materialized views for analytics (updated daily)

### Android Optimizations
1. **Memory Management:**
   - `@Parcelize` data classes for navigation
   - Lazy loading of heavy UI components
   - Image loading with Coil + memory/disk caching
   
2. **Database Performance:**
   - Room queries use `suspend` functions (no blocking)
   - Bulk operations via `@Transaction` methods
   - Database migrations tested with real data

### Backend Caching Strategy
```typescript
// Redis caching layers
- User sessions: 7 days TTL
- Leaderboards: 5 minute TTL (high read volume)
- Quest data: 1 hour TTL (admin controlled)
- Analytics aggregates: 24 hour TTL
```

## Indian Market Specific Features

### Payment Integration
**Primary:** Razorpay for superior Indian coverage
- UPI, cards, net banking, wallets (Paytm, PhonePe)
- Subscription webhook handling with idempotency
- GST calculation and invoicing

**Pricing Strategy:**
- Freemium: Core habits + basic RPG (unlimited)
- Premium: ₹99/month or ₹999/year (17% discount)
  - Advanced analytics
  - Exclusive cosmetics
  - Priority support

### Localization Notes
- **Phase 1:** English only (92% of smartphone users comfortable)
- **Phase 2:** Hindi, Tamil, Bengali (covers 80% of market)
- **Number Formats:** Indian numbering (1,00,000 vs 100,000)
- **Calendar:** Gregorian with optional Hindu calendar holidays

### Data Residency Compliance
- **Storage:** AWS Mumbai region exclusively
- **Backup:** Cross-AZ but within India boundary
- **CDN:** CloudFront with India edge locations
- **Logs:** Retain 90 days max (DPDP Act compliance)

## Monitoring & Observability

### Key Metrics to Track
```yaml
Business Metrics:
  - Daily/Monthly Active Users (DAU/MAU)
  - Habit completion rate (target: >70%)
  - User retention (D1, D7, D30)
  - Premium conversion rate (target: 5%)
  - Average session duration

Technical Metrics:
  - API response times (P95 < 200ms)
  - Database query performance
  - Mobile crash rate (<0.1%)
  - Sync success rate (>99%)
  - Error rates by endpoint
```

### Alerting Strategy
- **Critical:** Payment failures, database downtime, 5xx > 1%
- **Warning:** High response times, sync failures, low disk space
- **Info:** New user registrations, feature usage

## Security Considerations & Threats

### OWASP Mobile Top 10 Mitigations
1. **M1 - Platform Misuse:** Proper permission requests, secure keychain usage
2. **M2 - Insecure Data:** SQLCipher encryption, no sensitive data in logs
3. **M3 - Insecure Comms:** Certificate pinning, TLS 1.3 only
4. **M4 - Auth Issues:** JWT best practices, biometric unlock option
5. **M5 - Crypto Issues:** Standard algorithms only (AES-256, RSA-2048)

### API Security Threats
- **SQL Injection:** Prisma ORM protection + prepared statements
- **Rate Limiting:** Redis-based distributed rate limiter
- **JWT Security:** Short-lived access tokens, refresh rotation
- **CORS:** Strict origin policies for admin panel

## Scalability Roadmap

### Current Capacity (Single Region)
- **Users:** 100K concurrent, 1M registered
- **Database:** 1TB PostgreSQL (vertical scaling headroom)
- **API:** 10K RPS with horizontal pod scaling
- **Storage:** 10TB S3 for user uploads and assets

### Scaling Thresholds & Actions
```yaml
10K Users:
  - Add Redis cluster for session storage
  - Implement database connection pooling

50K Users:
  - Add read replicas for analytics queries
  - Implement CDN for static assets
  - Horizontal backend scaling (3+ pods)

100K Users:
  - Database partitioning by user_id hash
  - Multiple Redis instances (sharding)
  - Background job processing (Bull/BullMQ)

500K Users:
  - Multi-region deployment (Mumbai + Bangalore)
  - Event-driven architecture with message queues
  - Microservices separation (auth, habits, quests)
```

## Development Workflow

### Git Strategy
- **main:** Production releases only
- **develop:** Integration branch for features
- **feature/\*:** Individual feature branches
- **release/\*:** Release preparation branches

### Testing Strategy
```yaml
Unit Tests:
  - Android ViewModels: >70% coverage
  - Backend Services: >80% coverage
  - Critical paths: 100% coverage

Integration Tests:
  - API contract testing
  - Database migration testing
  - Authentication flows

E2E Tests:
  - Critical user journeys
  - Payment flows
  - Sync scenarios
```

### Code Quality Gates
- **TypeScript:** Strict mode enabled, no `any` types
- **Kotlin:** detekt linting, ktlint formatting
- **Pre-commit:** Husky hooks for linting + tests
- **PR Requirements:** 2 approvals, all checks pass

## Deployment Strategy

### Environments
1. **Development:** Local docker-compose setup
2. **Staging:** AWS with minimal resources, auto-deployed from develop
3. **Production:** AWS with full resources, manual approval required

### Blue-Green Deployment
- **Database Migrations:** Backward-compatible changes only
- **API Versioning:** `/v1/` prefix, 6-month deprecation cycle
- **Mobile Releases:** Gradual rollout (5% → 25% → 100%)

### Rollback Strategy
- **Backend:** Previous Docker image redeployment (<5 minutes)
- **Database:** Point-in-time recovery (up to 35 days)
- **Mobile:** Emergency update via Play Console

## Known Limitations & Technical Debt

### Current Limitations
1. **No real-time multiplayer:** Guild interactions are async only
2. **Limited offline time:** 7-day max before forced sync required
3. **Single currency:** No multi-region pricing yet
4. **Basic analytics:** No cohort analysis or funnel tracking

### Technical Debt Items
1. **Android:** Migrate to Kotlin Multiplatform for iOS preparation
2. **Backend:** Extract notification service to separate microservice
3. **Database:** Implement read replicas for analytics queries
4. **Monitoring:** Set up proper APM (Datadog/New Relic)

### Performance Bottlenecks (Future)
1. **Leaderboard queries:** Will need Redis optimization at scale
2. **File uploads:** Direct S3 upload instead of proxy through API
3. **Quest evaluation:** Move complex logic to background jobs
4. **Push notifications:** Batch sending for efficiency

## Compliance & Legal

### Privacy by Design
- **Data Minimization:** Only collect necessary user data
- **Purpose Limitation:** Clear consent for each data use
- **Storage Limitation:** Auto-delete inactive accounts after 2 years
- **Transparency:** In-app privacy dashboard for user control

### GDPR Compliance (Global Users)
- **Right to Access:** API endpoint for data export
- **Right to Rectification:** User profile editing
- **Right to Erasure:** Account deletion with 30-day grace
- **Right to Portability:** JSON export of all user data

### Indian Data Protection (DPDP Act 2023)
- **Data Localization:** All processing in Indian boundaries
- **Consent Management:** Granular consent for optional features
- **Breach Notification:** 72-hour reporting to authorities
- **Data Protection Officer:** Designated contact for compliance

## Cost Projections (Monthly)

### Infrastructure Costs (AWS Mumbai)
```yaml
10K Users:
  - RDS: $200 (db.t3.large)
  - EC2: $150 (t3.medium x2)
  - ElastiCache: $100 (cache.t3.micro)
  - S3 + CloudFront: $50
  Total: ~$500/month

50K Users:
  - RDS: $800 (db.r5.xlarge + read replica)
  - EKS: $400 (cluster + nodes)
  - ElastiCache: $300 (cache.r5.large cluster)
  - S3 + CloudFront: $200
  Total: ~$1,700/month
```

### Development Costs (Tools)
- **Sentry:** $26/month (10K errors)
- **Firebase:** $25/month (FCM messaging)
- **Figma:** $15/month (design team)
- **GitHub:** $4/month per developer
- **Domain + SSL:** $20/year

## Contact & Ownership

**Technical Lead:** NOT_GENERATED - Replace with actual team contact  
**Repository:** NOT_GENERATED - Update with actual GitHub URL  
**Slack Channel:** #habitsaga-dev  
**Documentation:** This file + `/docs/` folder  

**Code Review Guidelines:** All changes require peer review  
**Security Contact:** security@habitsaga.com  
**Emergency Contacts:** Listed in `/docs/DEPLOYMENT_GUIDE.md`  

---
**Last Updated:** October 27, 2025  
**Next Review:** November 15, 2025 (Sprint retrospective)