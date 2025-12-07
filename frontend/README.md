# MCI Next.js Frontend Template

Modern Next.js template dengan Clean Architecture, shadcn/ui components, multi-language support, dan best practices.

**Built by MCI Team**

## Tech Stack

- **Next.js 14** - React framework dengan App Router
- **TypeScript** - Type safety
- **Tailwind CSS** - Utility-first CSS
- **shadcn/ui** - Radix UI + Tailwind components
- **Redux Toolkit** - State management
- **React Query** - Data fetching & caching
- **React Hook Form + Zod** - Form handling & validation
- **Recharts** - Chart library
- **pnpm** - Fast, disk space efficient package manager

## Features

- Dark/Light/System Theme Mode
- Multi-language Support (English & Indonesian)
- Clean Architecture Structure
- Responsive Sidebar & Header
- Complete UI Component Showcase with Code Snippets
- Form Validation Examples
- Data Table with Sorting/Filtering/Pagination
- Chart Visualizations
- API Integration Examples
- Carousel, AspectRatio, and more components
- GitLab CI/CD Pipeline (ESLint, TypeScript, Build)
- Git Hooks for Branch Protection (Husky)

## Project Structure

```
src/
├── app/                    # Next.js App Router
│   ├── (dashboard)/        # Dashboard route group
│   │   ├── components/     # Components showcase
│   │   ├── forms/          # Forms showcase
│   │   ├── tables/         # Tables showcase
│   │   ├── charts/         # Charts showcase
│   │   ├── feedback/       # Feedback components
│   │   ├── examples/       # API examples
│   │   ├── settings/       # Settings page
│   │   └── layout.tsx      # Dashboard layout
│   ├── globals.css         # Global styles
│   ├── layout.tsx          # Root layout
│   └── providers.tsx       # App providers
│
├── core/                   # Core/Infrastructure layer
│   ├── api/                # API client (axios)
│   ├── config/             # App configuration
│   ├── hooks/              # Custom hooks
│   ├── i18n/               # Internationalization
│   │   └── locales/        # Language files (en, id)
│   ├── types/              # TypeScript types
│   └── utils/              # Utility functions
│
├── shared/                 # Shared/Presentation layer
│   └── components/
│       ├── ui/             # UI components (shadcn/ui)
│       └── layout/         # Layout components (Sidebar, Header)
│
├── features/               # Feature modules (domain layer)
│   └── [feature]/
│       ├── components/     # Feature-specific components
│       ├── hooks/          # Feature hooks
│       ├── types/          # Feature types
│       └── api/            # Feature API calls
│
└── store/                  # Redux store
    ├── slices/             # Redux slices
    │   └── settingsSlice   # Theme, language, sidebar state
    └── index.ts            # Store configuration
```

## Getting Started

### Prerequisites

- Node.js 18+
- pnpm (recommended) or npm

### Installation

```bash
# Clone repository
git clone <repository-url>
cd nextjs-frontend

# Install pnpm if not installed
npm install -g pnpm

# Install dependencies
pnpm install

# Copy environment file
cp .env.example .env.local

# Run development server
pnpm dev
```

Open [http://localhost:5051](http://localhost:5051)

## Available Scripts

| Command             | Description                |
| ------------------- | -------------------------- |
| `pnpm dev`          | Start development server   |
| `pnpm build`        | Build for production       |
| `pnpm start`        | Start production server    |
| `pnpm lint`         | Run ESLint                 |
| `pnpm format`       | Format code with Prettier  |
| `pnpm typecheck`    | Run TypeScript check       |

## UI Components

All components available at `/components` with copyable code snippets:

- **Button** - Variants: default, secondary, destructive, outline, ghost, link
- **Card** - Flexible container with header, content, footer
- **Badge** - Labels and status indicators
- **Avatar** - User avatar with fallback
- **Accordion** - Expandable content sections
- **Tabs** - Tab navigation
- **Dialog/Modal** - Modal dialogs
- **Alert Dialog** - Confirmation dialogs
- **Dropdown Menu** - Context menus
- **Tooltip** - Hover information
- **Table** - Data display
- **Carousel** - Image/content slider
- **AspectRatio** - Maintain media ratios
- **CodeBlock** - Copyable code snippets
- Form elements (Input, Select, Checkbox, Switch, Textarea, Slider)

## Multi-language Support

The template supports English and Indonesian languages. Language can be changed from:
- Settings page (`/settings`)
- Header dropdown

### Using translations in components:

```typescript
import { useTranslations } from '@/core/hooks';

function MyComponent() {
  const { t, language } = useTranslations();

  return <h1>{t('dashboard.title')}</h1>;
}
```

### Adding new translations:

1. Edit `src/core/i18n/locales/en.ts` and `src/core/i18n/locales/id.ts`
2. Add your translation keys

## Theme Support

The template supports Light, Dark, and System theme modes.

Theme can be changed from:
- Settings page (`/settings`)
- Header theme toggle button

Theme is persisted via Redux and applies CSS classes to the root element.

## API Client Usage

```typescript
import { http } from '@/core/api';

// GET request
const users = await http.get<User[]>('/users');

// POST request
const newUser = await http.post<User>('/users', { name: 'John' });

// With React Query
const { data, isLoading } = useQuery({
  queryKey: ['users'],
  queryFn: () => http.get<User[]>('/users'),
});
```

## Adding New Features

1. Create a new folder at `src/features/[feature-name]/`
2. Structure:
   ```
   features/
   └── users/
       ├── components/    # Feature components
       ├── hooks/         # Feature hooks (useUsers, etc)
       ├── types/         # Feature types
       └── api/           # API functions
   ```
3. Export from index.ts

## Customization

### Theme Colors

Edit CSS variables in `src/app/globals.css`:

```css
:root {
  --primary: 222.2 47.4% 11.2%;
  --secondary: 210 40% 96.1%;
  /* ... */
}

.dark {
  --primary: 210 40% 98%;
  --secondary: 222.2 47.4% 11.2%;
  /* ... */
}
```

### Adding UI Components

1. Create file at `src/shared/components/ui/`
2. Export from `src/shared/components/ui/index.ts`

## Best Practices

1. **Folder Structure**: Follow clean architecture - core, shared, features
2. **Components**: Use components from `@/shared/components/ui`
3. **API Calls**: Use React Query with http client
4. **Forms**: Use React Hook Form + Zod
5. **State**: Local state with useState, global state with Redux
6. **Types**: Define types in appropriate folders
7. **i18n**: Use `useTranslations` hook for all text
8. **Package Manager**: Use pnpm for faster installs and disk efficiency

## GitLab CI/CD

The template includes a `.gitlab-ci.yml` file that runs:
- **ESLint** - Code linting
- **TypeScript Check** - Type validation
- **Build** - Production build verification

Pipeline runs automatically on every push to `main`, `develop`, and merge requests.

## Git Hooks (Branch Protection)

Git hooks are configured using Husky to prevent direct pushes to protected branches:

- **pre-push**: Blocks direct push to `main`/`master` branch
- **pre-commit**: Runs lint-staged on staged files

### Setup Git Hooks

After cloning the repository, run:

```bash
pnpm install
```

Husky will be automatically initialized via the `prepare` script.

### Bypassing Hooks (Not Recommended)

If you need to bypass hooks for emergency fixes:

```bash
git push --no-verify
```

## License

MIT

---

**MCI Team** - Modern Clean Interface Template
