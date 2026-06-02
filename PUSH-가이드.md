# GitHub에 올리기 (BANSEOK-KANG1)

로컬 커밋은 이미 되어 있을 수 있습니다. 아래만 하면 public repo 완료.

## 1. GitHub 로그인 (토큰 만료 시)

```bash
gh auth refresh -h github.com
# 또는
gh auth login
```

## 2. 원격 repo 생성 + push

```bash
cd /Users/kangbanseok/cnldjqvmfhwprxm/freelance-kit/github/PROJECT-1-sales-aggregator

gh repo create sales-aggregator --public --source=. --remote=origin --push
```

이미 repo가 있으면:

```bash
git remote add origin https://github.com/BANSEOK-KANG1/sales-aggregator.git
git branch -M main
git push -u origin main
```

## 3. 확인

브라우저: https://github.com/BANSEOK-KANG1/sales-aggregator

## 4. 이력서·당근에 넣을 링크

```
https://github.com/BANSEOK-KANG1/sales-aggregator
```

## 5. 다음 (포트폴리오 2번)

[../PROJECT-2-smb-web-templates/README.md](../PROJECT-2-smb-web-templates/README.md)
