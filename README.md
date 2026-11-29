<div align="center">

<img src="https://capsule-render.vercel.app/api?type=rect&color=0B1220&height=150&section=header&text=DUSKAFKA&fontSize=40&fontColor=E5E7EB&fontAlignY=40&desc=JAVA%20%2F%20SPRING%20BACKEND%20DEVELOPER&descSize=15&descAlignY=72" alt="Duskafka - Java Backend Developer" />

### Java · Spring Boot 기반 백엔드 개발자

**외부 연동의 동시성·장애 문제를 재현 가능한 테스트로 검증하고, 성능과 데이터 정합성을 개선합니다.**

<a href="https://velog.io/@duskafka">
  <img src="https://img.shields.io/badge/Tech%20Blog-20C997?style=flat-square&logo=velog&logoColor=white" alt="Tech Blog" />
</a>
<a href="https://github.com/Duskafka">
  <img src="https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github&logoColor=white" alt="GitHub" />
</a>

</div>

---

## 👨‍💻 About Me

- Java와 Spring Boot를 중심으로 **서비스의 설계부터 구현, 테스트, 배포**까지 경험하고 있습니다.
- Spring Data JPA와 QueryDSL을 활용한 데이터 접근, Redis 기반 캐싱과 동시성 제어에 관심이 있습니다.
- 외부 시스템 연동에서 발생하는 **장애·중복 처리·경합 조건**을 재현 테스트로 검증하고 해결하는 과정을 중요하게 생각합니다.
- 개인 프로젝트를 직접 운영 가능한 형태로 완성하고, 기술적 의사결정과 트러블슈팅을 기록합니다.

## 📊 Engineering Highlights

| **98%** | **2.5×** | **100%** | **394×** |
|:---:|:---:|:---:|:---:|
| Tomcat 워커 점유 감소 | 처리량 증가 | 중복 메시지 정합성 | 목록 조회 단축 |
| p95 `101 → 2` | `398.6 → 993.7 TPS` | 중복 전달 `100건 → 결과 20건` | `21ms → 0.053ms` |
| 동시 100 · 외부 지연 500ms | 동시 500 · 워커 p95 `200 → 6` | LocalStack + MySQL · 3회 검증 | 51.8만 행 · Warm |

> 수치는 Aetheria 프로젝트의 로컬 Docker / Testcontainers 기반 재현 측정 결과입니다. 운영 환경의 성능을 의미하지 않으며, 각 측정 조건과 한계는 아래 문서에 정리했습니다.

- [WebClient 외부 호출의 Tomcat 워커 점유 측정](https://github.com/Aetheria-Tech/Aetheria-Service/blob/master/docs/benchmark/01-thread-occupancy.md)
- [동시성 증가에 따른 처리량 측정](https://github.com/Aetheria-Tech/Aetheria-Service/blob/master/docs/benchmark/01b-thread-occupancy-scale.md)
- [SQS 중복 전달 멱등성 검증](https://github.com/Aetheria-Tech/Aetheria-Service/blob/master/docs/benchmark/02-sqs-idempotency-consistency.md)
- [MySQL 인덱스 적용 및 조회 성능 측정](https://github.com/Aetheria-Tech/Aetheria-Service/blob/master/docs/troubleshooting/13-running-art-query-indexes.md)

## 🛠 Tech Stack

### Backend

![Java 17](https://img.shields.io/badge/Java%2017-ED8B00?style=flat-square&logo=openjdk&logoColor=white)
![Spring Boot](https://img.shields.io/badge/Spring%20Boot-6DB33F?style=flat-square&logo=springboot&logoColor=white)
![Spring MVC](https://img.shields.io/badge/Spring%20MVC-6DB33F?style=flat-square&logo=spring&logoColor=white)
![Spring Security](https://img.shields.io/badge/Spring%20Security-6DB33F?style=flat-square&logo=springsecurity&logoColor=white)
![Spring Data JPA](https://img.shields.io/badge/Spring%20Data%20JPA-59666C?style=flat-square&logo=hibernate&logoColor=white)
![QueryDSL](https://img.shields.io/badge/QueryDSL-0769AD?style=flat-square)
![Spring Batch](https://img.shields.io/badge/Spring%20Batch-6DB33F?style=flat-square&logo=spring&logoColor=white)
![WebClient](https://img.shields.io/badge/WebClient-6DB33F?style=flat-square&logo=spring&logoColor=white)

### Database & Cache

![MySQL 8](https://img.shields.io/badge/MySQL%208-4479A1?style=flat-square&logo=mysql&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white)
![Flyway](https://img.shields.io/badge/Flyway-CC0200?style=flat-square&logo=flyway&logoColor=white)

### Infrastructure & Cloud

![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-232F3E?style=flat-square&logo=amazonaws&logoColor=white)
![EC2](https://img.shields.io/badge/EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white)
![RDS](https://img.shields.io/badge/RDS-527FFF?style=flat-square&logo=amazonrds&logoColor=white)
![S3](https://img.shields.io/badge/S3-569A31?style=flat-square&logo=amazons3&logoColor=white)
![SQS](https://img.shields.io/badge/SQS-FF4F8B?style=flat-square&logo=amazonsqs&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)

### Test & Observability

![JUnit 5](https://img.shields.io/badge/JUnit%205-25A162?style=flat-square&logo=junit5&logoColor=white)
![Mockito](https://img.shields.io/badge/Mockito-78A641?style=flat-square)
![Testcontainers](https://img.shields.io/badge/Testcontainers-17A2B8?style=flat-square)
![JMeter](https://img.shields.io/badge/JMeter-D22128?style=flat-square&logo=apachejmeter&logoColor=white)
![Spring Actuator](https://img.shields.io/badge/Spring%20Actuator-6DB33F?style=flat-square&logo=spring&logoColor=white)

---

## 🚀 Projects

### 1. [Aetheria](https://github.com/Aetheria-Tech/Aetheria-Service)

**AI 러닝 아트 코스 생성 서비스** · 팀 프로젝트(3명) · `2025.06 – 2026.07`

백엔드 전 영역을 단독으로 설계하고 구현했습니다. 사용자의 요청을 받아 AI 추론을 비동기로 실행하고, 생성 결과를 러닝 코스로 변환해 전달하는 서버입니다.

**기술 스택** · Java 17 · Spring Boot 3.5.8 · Spring Data JPA · QueryDSL · MySQL · Redis · WebClient · AWS S3 / SageMaker / SQS

- SageMaker 비동기 추론부터 S3 결과 저장, SQS 콜백, DB 반영, SSE 알림까지 이어지는 비동기 파이프라인을 구현했습니다.
- SQS 중복 전달 100건을 20건의 고유 결과로 수렴시키고(유실·중복·오탐 0), 비관적 락과 멱등 처리로 콜백 경합을 해결했습니다. LocalStack·MySQL Testcontainers로 3회 반복 검증했습니다.
- 외부 API 대기 구간에 WebClient를 적용하고, Reactor 체인 내부의 블로킹 JPA·AWS 호출을 별도 스케줄러로 격리했습니다.
- Redis 기반 Rate Limit, Refresh Token Rotation, 분산 스케줄러 락 등 동시성·장애 대응 로직을 구현했습니다.

### 2. [Coding Mate](https://github.com/Duskafka/Coding-Mate)

**백준 풀이 기록·공유 서비스** · 개인 프로젝트 · `2025.04 – 2025.07`

기획부터 백엔드 개발, 배포 자동화까지 주도한 개인 프로젝트입니다.

**기술 스택** · Java 17 · Spring Boot 3.3.5 · Spring Security · Spring Data JPA · QueryDSL · Spring Batch · MySQL · Redis · Docker · AWS EC2 / RDS

- 이메일 인증 회원가입과 JWT 기반 인증을 구현했습니다.
- Spring Batch로 일간 랭킹을 집계하고 Redis에 캐싱했습니다.
- GitHub Actions를 이용해 빌드·통합 테스트·Docker 이미지 배포 과정을 자동화했습니다.

### 3. [CodeForCode](https://github.com/Duskafka/code-for-code)

**AI 코딩 테스트 학습 커뮤니티** · 팀 프로젝트 · `2024.10 – 2024.11`

백엔드 담당으로 인증, 게시판 API, AI 연동 기능을 개발했습니다.

**기술 스택** · Java 17 · Spring Boot · Spring Security · Spring Data JPA · QueryDSL · Redis · Gemini API

- JWT 기반 인증과 Redis 토큰 저장 기능을 구현했습니다.
- Gemini API를 연동해 주제와 난이도에 따른 코딩 테스트 문제 생성을 구현했습니다.
- QueryDSL 기반 검색·랭킹 조회와 AOP 로깅, 전역 예외 처리를 적용했습니다.

---

## 📚 Learning & Notes

- [TroubleShooting](https://github.com/Duskafka/TroubleShooting) — 프로젝트와 학습 과정에서 마주한 DB·Spring Boot 문제와 해결 과정을 기록합니다.
- [TODO-WebFlux](https://github.com/Duskafka/TODO-WebFlux) — Spring WebFlux, R2DBC, SSE, Reactive Programming을 실습합니다.
- [Velog](https://velog.io/@duskafka) — 기술 학습 및 개발 기록

---

<div align="center">

**작동하는 코드에서 멈추지 않고, 왜 그렇게 동작하는지 설명할 수 있는 개발자가 되겠습니다.**

</div>
