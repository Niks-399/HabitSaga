
# Create a comprehensive repository structure for HabitSaga
# I'll generate the file tree and key file contents

repo_structure = """
HabitSaga/
├── README.md
├── DEV_NOTES.md
├── ACCEPTANCE_CHECKLIST.md
├── docker-compose.yml
├── .gitignore
├── .github/
│   └── workflows/
│       ├── android-build.yml
│       ├── backend-ci.yml
│       └── deploy-staging.yml
├── mobile/
│   ├── android-app/
│   │   ├── app/
│   │   │   ├── build.gradle.kts
│   │   │   ├── proguard-rules.pro
│   │   │   └── src/
│   │   │       ├── main/
│   │   │       │   ├── AndroidManifest.xml
│   │   │       │   ├── java/com/habitsaga/
│   │   │       │   │   ├── HabitSagaApplication.kt
│   │   │       │   │   ├── di/
│   │   │       │   │   │   ├── AppModule.kt
│   │   │       │   │   │   ├── DatabaseModule.kt
│   │   │       │   │   │   └── NetworkModule.kt
│   │   │       │   │   ├── data/
│   │   │       │   │   │   ├── local/
│   │   │       │   │   │   │   ├── HabitSagaDatabase.kt
│   │   │       │   │   │   │   ├── dao/
│   │   │       │   │   │   │   │   ├── HabitDao.kt
│   │   │       │   │   │   │   │   ├── UserDao.kt
│   │   │       │   │   │   │   │   ├── QuestDao.kt
│   │   │       │   │   │   │   │   └── ItemDao.kt
│   │   │       │   │   │   │   └── entities/
│   │   │       │   │   │   │       ├── UserEntity.kt
│   │   │       │   │   │   │       ├── HabitEntity.kt
│   │   │       │   │   │   │       ├── HabitInstanceEntity.kt
│   │   │       │   │   │   │       ├── QuestEntity.kt
│   │   │       │   │   │   │       ├── ItemEntity.kt
│   │   │       │   │   │   │       └── GuildEntity.kt
│   │   │       │   │   │   ├── remote/
│   │   │       │   │   │   │   ├── ApiService.kt
│   │   │       │   │   │   │   ├── AuthInterceptor.kt
│   │   │       │   │   │   │   └── dto/
│   │   │       │   │   │   │       ├── HabitDto.kt
│   │   │       │   │   │   │       ├── UserDto.kt
│   │   │       │   │   │   │       └── QuestDto.kt
│   │   │       │   │   │   ├── repository/
│   │   │       │   │   │   │   ├── HabitRepository.kt
│   │   │       │   │   │   │   ├── UserRepository.kt
│   │   │       │   │   │   │   ├── QuestRepository.kt
│   │   │       │   │   │   │   └── SyncRepository.kt
│   │   │       │   │   │   └── sync/
│   │   │       │   │   │       ├── SyncManager.kt
│   │   │       │   │   │       ├── SyncWorker.kt
│   │   │       │   │   │       └── ConflictResolver.kt
│   │   │       │   │   ├── domain/
│   │   │       │   │   │   ├── model/
│   │   │       │   │   │   │   ├── User.kt
│   │   │       │   │   │   │   ├── Habit.kt
│   │   │       │   │   │   │   ├── Quest.kt
│   │   │       │   │   │   │   └── Item.kt
│   │   │       │   │   │   └── usecase/
│   │   │       │   │   │       ├── CompleteHabitUseCase.kt
│   │   │       │   │   │       ├── CalculateXpUseCase.kt
│   │   │       │   │   │       └── SyncDataUseCase.kt
│   │   │       │   │   └── ui/
│   │   │       │   │       ├── MainActivity.kt
│   │   │       │   │       ├── theme/
│   │   │       │   │       │   ├── Color.kt
│   │   │       │   │       │   ├── Theme.kt
│   │   │       │   │       │   └── Type.kt
│   │   │       │   │       ├── navigation/
│   │   │       │   │       │   └── NavGraph.kt
│   │   │       │   │       ├── onboarding/
│   │   │       │   │       │   ├── OnboardingScreen.kt
│   │   │       │   │       │   └── OnboardingViewModel.kt
│   │   │       │   │       ├── home/
│   │   │       │   │       │   ├── HomeScreen.kt
│   │   │       │   │       │   └── HomeViewModel.kt
│   │   │       │   │       ├── habit/
│   │   │       │   │       │   ├── HabitListScreen.kt
│   │   │       │   │       │   ├── HabitDetailScreen.kt
│   │   │       │   │       │   └── HabitViewModel.kt
│   │   │       │   │       ├── quest/
│   │   │       │   │       │   ├── QuestScreen.kt
│   │   │       │   │       │   └── QuestViewModel.kt
│   │   │       │   │       ├── inventory/
│   │   │       │   │       │   ├── InventoryScreen.kt
│   │   │       │   │       │   └── InventoryViewModel.kt
│   │   │       │   │       ├── avatar/
│   │   │       │   │       │   ├── AvatarScreen.kt
│   │   │       │   │       │   └── AvatarViewModel.kt
│   │   │       │   │       ├── analytics/
│   │   │       │   │       │   ├── AnalyticsScreen.kt
│   │   │       │   │       │   └── AnalyticsViewModel.kt
│   │   │       │   │       └── components/
│   │   │       │   │           ├── LevelUpDialog.kt
│   │   │       │   │           ├── LootRevealCard.kt
│   │   │       │   │           └── StreakIndicator.kt
│   │   │       │   └── res/
│   │   │       │       ├── values/
│   │   │       │       │   ├── strings.xml
│   │   │       │       │   └── colors.xml
│   │   │       │       └── drawable/
│   │   │       └── test/
│   │   │           └── java/com/habitsaga/
│   │   │               ├── viewmodel/
│   │   │               │   ├── HomeViewModelTest.kt
│   │   │               │   └── HabitViewModelTest.kt
│   │   │               └── repository/
│   │   │                   └── HabitRepositoryTest.kt
│   │   ├── build.gradle.kts
│   │   ├── settings.gradle.kts
│   │   ├── gradle.properties
│   │   └── local.properties.template
├── backend/
│   ├── api/
│   │   ├── package.json
│   │   ├── tsconfig.json
│   │   ├── Dockerfile
│   │   ├── .env.example
│   │   ├── prisma/
│   │   │   ├── schema.prisma
│   │   │   ├── migrations/
│   │   │   └── seed.ts
│   │   ├── src/
│   │   │   ├── main.ts
│   │   │   ├── app.module.ts
│   │   │   ├── auth/
│   │   │   │   ├── auth.module.ts
│   │   │   │   ├── auth.controller.ts
│   │   │   │   ├── auth.service.ts
│   │   │   │   ├── jwt.strategy.ts
│   │   │   │   └── dto/
│   │   │   │       ├── login.dto.ts
│   │   │   │       └── register.dto.ts
│   │   │   ├── users/
│   │   │   │   ├── users.module.ts
│   │   │   │   ├── users.controller.ts
│   │   │   │   ├── users.service.ts
│   │   │   │   └── dto/
│   │   │   │       └── update-user.dto.ts
│   │   │   ├── habits/
│   │   │   │   ├── habits.module.ts
│   │   │   │   ├── habits.controller.ts
│   │   │   │   ├── habits.service.ts
│   │   │   │   └── dto/
│   │   │   │       ├── create-habit.dto.ts
│   │   │   │       └── complete-habit.dto.ts
│   │   │   ├── quests/
│   │   │   │   ├── quests.module.ts
│   │   │   │   ├── quests.controller.ts
│   │   │   │   └── quests.service.ts
│   │   │   ├── items/
│   │   │   │   ├── items.module.ts
│   │   │   │   ├── items.controller.ts
│   │   │   │   └── items.service.ts
│   │   │   ├── guilds/
│   │   │   │   ├── guilds.module.ts
│   │   │   │   ├── guilds.controller.ts
│   │   │   │   └── guilds.service.ts
│   │   │   ├── admin/
│   │   │   │   ├── admin.module.ts
│   │   │   │   ├── admin.controller.ts
│   │   │   │   └── admin.service.ts
│   │   │   ├── metrics/
│   │   │   │   ├── metrics.controller.ts
│   │   │   │   └── metrics.service.ts
│   │   │   └── common/
│   │   │       ├── guards/
│   │   │       │   └── jwt-auth.guard.ts
│   │   │       ├── decorators/
│   │   │       │   └── current-user.decorator.ts
│   │   │       └── interceptors/
│   │   │           └── logging.interceptor.ts
│   │   └── test/
│   │       ├── auth.e2e-spec.ts
│   │       └── habits.e2e-spec.ts
├── web/
│   ├── admin/
│   │   ├── package.json
│   │   ├── tsconfig.json
│   │   ├── vite.config.ts
│   │   ├── index.html
│   │   ├── .env.example
│   │   └── src/
│   │       ├── main.tsx
│   │       ├── App.tsx
│   │       ├── pages/
│   │       │   ├── Login.tsx
│   │       │   ├── Dashboard.tsx
│   │       │   ├── QuestEditor.tsx
│   │       │   ├── UserList.tsx
│   │       │   └── Telemetry.tsx
│   │       ├── components/
│   │       │   ├── Sidebar.tsx
│   │       │   └── QuestForm.tsx
│   │       └── api/
│   │           └── client.ts
├── infra/
│   ├── terraform/
│   │   ├── main.tf
│   │   ├── variables.tf
│   │   ├── outputs.tf
│   │   ├── modules/
│   │   │   ├── networking/
│   │   │   │   └── main.tf
│   │   │   ├── database/
│   │   │   │   └── main.tf
│   │   │   ├── storage/
│   │   │   │   └── main.tf
│   │   │   └── compute/
│   │   │       └── main.tf
│   │   └── environments/
│   │       ├── dev.tfvars
│   │       └── prod.tfvars
│   └── monitoring/
│       ├── prometheus.yml
│       └── grafana-dashboards/
│           └── habitsaga-dashboard.json
├── design/
│   ├── figma-export.json
│   ├── design-tokens.json
│   ├── assets/
│   │   ├── icons/
│   │   │   └── (40 SVG icons - generated separately)
│   │   └── avatars/
│   │       └── (cosmetic items - generated separately)
│   └── DESIGN_SPEC.md
├── docs/
│   ├── API_SPEC.md
│   ├── openapi.yaml
│   ├── postman_collection.json
│   ├── PRIVACY_POLICY.md
│   ├── BUILD_INSTRUCTIONS.md
│   └── DEPLOYMENT_GUIDE.md
└── scripts/
    ├── setup-dev.sh
    └── seed-database.sh
"""

print("HabitSaga Repository Structure:")
print(repo_structure)
print("\n" + "="*80)
print("Starting file content generation...")
