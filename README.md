# Playwright Testing Project

This is a Playwright end-to-end testing project with TypeScript support.

## Getting Started

### Prerequisites
- Node.js (v18 or higher)
- npm or yarn

### Installation

1. Install dependencies:
```bash
npm install
```

2. Install Playwright browsers:
```bash
npx playwright install
```

## Running Tests

### Run all tests
```bash
npm test
```

### Run tests in UI mode
```bash
npm run test:ui
```

### Run tests in debug mode
```bash
npm run test:debug
```

### Run tests with headed browser (visible)
```bash
npm run test:headed
```

### Run specific test file
```bash
npx playwright test tests/example.spec.ts
```

### Run tests matching a pattern
```bash
npx playwright test -g "navigation"
```

## Code Generation

Use Playwright's codegen feature to automatically generate test code:
```bash
npm run codegen
```

This will open a browser where you can interact with your application and Playwright will generate the test code.

## Project Structure

```
.
├── tests/                  # Test files (*.spec.ts)
├── playwright.config.ts    # Playwright configuration
├── tsconfig.json          # TypeScript configuration
├── package.json           # Project dependencies
└── README.md              # This file
```

## Configuration

Edit `playwright.config.ts` to:
- Change base URL
- Configure browser options
- Add fixtures
- Setup web server
- Configure reporters

## Reports

After running tests, view the HTML report:
```bash
npx playwright show-report
```

## More Information

- [Playwright Documentation](https://playwright.dev)
- [Best Practices](https://playwright.dev/docs/best-practices)
- [Debugging Guide](https://playwright.dev/docs/debug)
