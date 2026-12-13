# JumpLander Skills

**Free, reusable AI agent skills for software engineering.**

Building AI agents & infrastructure — JX

[JumpLander](https://jumplander.org) · [Agent Skills format](https://agentskills.io/specification)

## About

An independently usable collection of instruction-based skills for coding agents. Each skill provides a task-specific workflow, execution boundaries, deliverables and acceptance checks. No commercial JX source code or credentials are included.

## Skill catalog

| Skill | Purpose | فارسی |
|---|---|---|
| [repository-onboarding](skills/repository-onboarding/SKILL.md) | Map an unfamiliar repository before development or maintenance. | شناخت ساختار پروژه |
| [bug-root-cause](skills/bug-root-cause/SKILL.md) | Diagnose reproducible software failures before proposing a minimal fix. | تحلیل ریشه‌ای خطا |
| [code-review](skills/code-review/SKILL.md) | Review a code change for correctness, maintainability and regressions. | بازبینی کد |
| [safe-refactoring](skills/safe-refactoring/SKILL.md) | Improve code structure while preserving observable behavior. | بازآرایی ایمن |
| [unit-test-design](skills/unit-test-design/SKILL.md) | Design meaningful unit and regression tests for existing functions. | طراحی تست واحد |
| [application-security-review](skills/application-security-review/SKILL.md) | Perform defensive source-code review for common application vulnerabilities. | بازبینی امنیت نرم‌افزار |
| [api-contract-review](skills/api-contract-review/SKILL.md) | Review HTTP API contracts for consistency and client compatibility. | بررسی قرارداد API |
| [database-migration-review](skills/database-migration-review/SKILL.md) | Review database schema migrations for data preservation and rollback readiness. | بررسی مهاجرت دیتابیس |
| [performance-investigation](skills/performance-investigation/SKILL.md) | Investigate software performance using reproducible measurements. | تحلیل عملکرد نرم‌افزار |
| [technical-documentation](skills/technical-documentation/SKILL.md) | Write accurate developer documentation based on actual code and configuration. | مستندسازی فنی |
| [dependency-audit](skills/dependency-audit/SKILL.md) | Review project dependencies for maintenance, compatibility and known risk. | ممیزی وابستگی‌ها |
| [release-readiness](skills/release-readiness/SKILL.md) | Assess whether a software release is ready for controlled deployment. | ارزیابی آمادگی انتشار |

## Usage

Copy the selected skill directory into the skill discovery location supported by your agent, or provide its SKILL.md as task instructions manually. Consult your client documentation for its actual installation path. Example request: `Use bug-root-cause to investigate the failing checkout test. Do not edit files yet.`

These are instruction packages, not executable plugins. Tools and permissions depend on the host agent. Native integration with JX or other clients has not been tested.

## Validation

Run `python scripts/validate.py` for local structural checks. This does not measure agent task performance. See `EVALUATION.md` for suggested behavioral tests.

## License

Free release candidate. The repository owner should select and approve a public license before publishing; no open-source license is asserted in this draft.

## فارسی

مجموعه رایگان مهارت‌های جامپ‌لندر برای تحلیل کد، دیباگ، تست، امنیت، دیتابیس و انتشار نرم‌افزار. هر مهارت مستقل است و بدون دسترسی به هسته تجاری JX قابل استفاده است.
