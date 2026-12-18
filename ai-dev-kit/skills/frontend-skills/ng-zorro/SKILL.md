---
name: ng-zorro
description: NG-ZORRO (ng-zorro-antd) — the official Ant Design implementation for Angular. Use whenever adding, configuring, theming, or debugging Ant Design UI in the Angular app — nz-* components, @ant-design/icons-angular icons, i18n via provideNzI18n/NzI18nService, and theming. Always consult the version-matched official docs (https://ng.ant.design/llms.txt and https://ng.ant.design/llms-full.txt) before implementing; never invent component inputs, icon names, or theme variables.
license: MIT
metadata:
  source: https://github.com/NG-ZORRO/ng-zorro-antd
---

# NG-ZORRO — Ant Design for Angular

`ng-zorro-antd` is the official enterprise-class Angular implementation of Ant Design. Match the installed `ng-zorro-antd` major to the Angular major (e.g. v22 ↔ Angular 22).

## Official docs (consult before implementing)

- Machine-readable index: https://ng.ant.design/llms.txt
- Full component APIs: https://ng.ant.design/llms-full.txt
- Theme customization: https://ng.ant.design/docs/customize-theme/en

## Setup

- Import components from their standalone entry points, e.g. `NzButtonModule` from `ng-zorro-antd/button`, `NzLayoutModule` from `ng-zorro-antd/layout`, `NzDropDownModule` from `ng-zorro-antd/dropdown`, `NzTypographyModule` from `ng-zorro-antd/typography`.
- Icons: register with `provideNzIcons([...])` from `ng-zorro-antd/icon`, importing icon definitions from `@ant-design/icons-angular/icons`; render with `<nz-icon nzType="..." />`. Verify icon names against the official icon list.
- i18n: set the component locale with `provideNzI18n(pt_BR)` (or `en_US`) from `ng-zorro-antd/i18n`; switch at runtime with `NzI18nService.setLocale(...)`.
- Since v21, NG-ZORRO uses native animations — `@angular/animations` is not required.

## Theming (build constraint — verified)

Ant Design / NG-ZORRO theming is Less-based (`@primary-color`, `@border-radius-base`, `@link-color`, dark theme, etc.). Two mechanisms exist:

- Full theming (primary + surfaces + radius + dark): override Less variables by importing `ng-zorro-antd/ng-zorro-antd.less` (light) or `ng-zorro-antd/ng-zorro-antd.dark.less` (dark). This needs a Less toolchain with inline JS enabled — i.e. Angular's webpack builder (`@angular-builders/custom-webpack` + `less-loader` `modifyVars` / `javascriptEnabled`). Angular's esbuild `@angular/build` builder does NOT enable Less inline JS, so it cannot compile ng-zorro's Less.
- Primary-color only, no Less: use `ng-zorro-antd/ng-zorro-antd.variable.min.css` and set the `--ant-primary-*` CSS variables at runtime. Works with any builder but themes only the primary color (light); no dark, no radius.

## Angular & TypeScript best practices (NG-ZORRO AGENTS.md)

- Use strict type checking; prefer type inference when obvious; avoid `any`, use `unknown` when uncertain.
- Always use standalone components over NgModules; do NOT set `standalone: true` (default in v20+).
- Use signals for state; `computed()` for derived state; `input()`/`output()` functions, not decorators.
- Do NOT use `@HostBinding`/`@HostListener`; use the `host` object. Do NOT use `ngClass`/`ngStyle`; use `class`/`style` bindings.
- Use native control flow (`@if`, `@for`, `@switch`); no arrow functions in templates.
- Prefer Reactive forms; use the async pipe for observables.
- Services: single responsibility, `providedIn: 'root'`, use `inject()`.
- Accessibility: pass AXE checks, WCAG AA (focus management, contrast, ARIA).
- Implement lazy loading for feature routes; use `NgOptimizedImage` for static images (not base64).
