# TASK-DEPLOY-AZURE 작업 기록

- 저장소: BackEnd
- 작업 ID: `TASK-DEPLOY-AZURE`
- 원본 기록 시각: 2026-11-08T06:35:34Z
- 원본 문서의 implementation_status: `IMPLEMENTING`
- 원본 문서의 work_status: `IN_REVIEW`
- 원본 문서의 verification_status: `PARTIAL`
- 원본 문서의 integration_status: `PR_REVIEW`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`

## 작업 분석

Azure VM(B2ts_v2) + Azure MySQL(B1ms) 운영 배포 구성을 PR #51 로 올렸다. EC2 공용 DB(V1~V10)를 Azure DB 로 옮겼고 서버 .env·GitHub Secrets 준비가 끝났다. 병합(=첫 배포)과 헬스체크 확인이 남았다.

## 원본 작업 기록

- 2026-11-08T06:35:34Z · [TASK-DEPLOY-AZURE 작업 기록](https://github.com/26-2-CapstoneDesign/BackEnd/blob/e36dda96b198ed8dc1c08bc09ebd05d2708a150c/youth-guide-api/docs/worklogs/TASK-DEPLOY-AZURE__claude-code__20261108T063534Z.md)

## 기록 문서 변경 커밋

- 2026-11-08 15:46 KST · [upbit123](../people/e18eadd07160.md) · [배포 : Azure VM + Azure MySQL 운영 배포 구성 추가 (Dockerfile·compose·Caddy·prod 프로필·Actions)](../commits/BE-e1ad4bb56edf62b00a964803b8564d9714e1c4f8.md)
- 2026-11-08 15:57 KST · [upbit123](../people/e18eadd07160.md) · [배포 : .env.example 메일 항목 주석 처리 (빈 SPRING_MAIL_HOST 는 메일 발송 실패), 작업 기록 갱신](../commits/BE-37abee6271a675999b47c7c4998f1fad9b83a44c.md)
- 2026-11-08 16:05 KST · [upbit123](../people/e18eadd07160.md) · [Merge pull request #51 from 26-2-CapstoneDesign/jh-deploy-azure-vm](../commits/BE-006b8282e930cbf2f6c03b29089864fa48212841.md)
- 2026-11-08 20:23 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge remote-tracking branch 'origin/develop' into feature-12-02-job-preference](../commits/BE-e59070e3b2e10b2940207bc81ad05a40604976e3.md)
- 2026-11-08 21:25 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge remote-tracking branch 'origin/develop' into feature-12-03-acquired-certificate](../commits/BE-af59df7e560f413ec7d22028f2e50c01632f9b64.md)
- 2026-11-09 06:29 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge branch 'develop' into feature-08-02-home-calendar-session-hide](../commits/BE-31298ad644524277f0d15603341de49ae938b891.md)
- 2026-11-09 21:57 KST · [김혜린](../people/596e11d9245e.md) · [Merge remote-tracking branch 'origin/develop' into feature-08-04-home-upcoming-schedule](../commits/BE-d3a120ee18d63b4916844c4a0a842019f9f821b3.md)
- 2026-11-09 22:02 KST · [김혜린](../people/596e11d9245e.md) · [Merge branch 'develop' into feature-08-07-home-certificate-recommend](../commits/BE-0a631781b631fde9709ba46633eb1fc300f2e64e.md)

상태와 설명은 원본 작업 기록의 주장입니다. 실행 여부와 실제 담당 범위는 연결된 코드·검증 기록에서 확인하세요.
