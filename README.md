# edusite-baholar — GitHub Actions CI/CD namunasi

![CI/CD](https://github.com/<GITHUB_USERNAME>/edusite-baholar/actions/workflows/ci-cd.yml/badge.svg)

Har bir `main` ga push qilinganda:
1. **Lint va testlar** — flake8 + pytest (Python 3.11 va 3.12 da)
2. **Docker image** — amd64 va arm64 uchun yig'iladi va Docker Hub'ga yuklanadi
3. **Smoke test** — image ishga tushirilib, API tekshiriladi

## Kerakli GitHub Secrets
| Nomi | Qiymati |
|---|---|
| `DOCKERHUB_USERNAME` | Docker Hub login |
| `DOCKERHUB_TOKEN` | Docker Hub → Account settings → Personal access tokens |
