<div align="center">

<img src="https://capsule-render.vercel.app/api?type=rect&color=0B1220&height=160&section=header&text=DUSKAFKA&fontSize=42&fontColor=E5E7EB&fontAlignY=40&desc=JAVA%20%2F%20SPRING%20BACKEND%20DEVELOPER&descSize=15&descAlignY=72" alt="Duskafka | Java Backend Developer" />

### Java · Spring Boot Backend Developer

**외부 연동의 동시성·장애 문제를 재현 가능한 테스트로 검증하고, 성능과 데이터 정합성을 개선합니다.**

<a href="https://github.com/Duskafka">
  <img src="https://img.shields.io/github/followers/Duskafka?style=for-the-badge&logo=github&logoColor=white&label=Followers&color=181717" alt="GitHub followers" />
</a>
<a href="https://github.com/Duskafka?tab=stars">
  <img src="https://img.shields.io/github/stars/Duskafka?style=for-the-badge&logo=github&logoColor=white&label=Stars&color=181717" alt="GitHub stars" />
</a>
<a href="https://velog.io/@duskafka">
  <img src="https://img.shields.io/badge/Velog-Tech%20Blog-20C997?style=for-the-badge&logo=velog&logoColor=white" alt="Tech blog" />
</a>

</div>

---

## Profile

- Java와 Spring Boot를 중심으로 서비스의 설계부터 구현, 테스트, 배포까지 경험하고 있습니다.
- Spring Data JPA와 QueryDSL을 활용한 데이터 접근, Redis 기반 캐싱과 동시성 제어에 관심이 있습니다.
- 외부 시스템 연동에서 발생하는 장애·중복 처리·경합 조건을 재현 테스트로 검증하고 해결하는 과정을 중요하게 생각합니다.
- 개인 프로젝트를 직접 기획하고 운영 가능한 형태로 완성하며, 기술적 의사결정과 트러블슈팅을 기록합니다.

## Core Stack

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

### Infrastructure & Messaging

![AWS](https://img.shields.io/badge/AWS-232F3E?style=flat-square&logo=amazonaws&logoColor=white)
![Amazon EC2](https://img.shields.io/badge/EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white)
![Amazon RDS](https://img.shields.io/badge/RDS-527FFF?style=flat-square&logo=amazonrds&logoColor=white)
![Amazon S3](https://img.shields.io/badge/S3-569A31?style=flat-square&logo=amazons3&logoColor=white)
![Amazon SQS](https://img.shields.io/badge/SQS-FF4F8B?style=flat-square&logo=amazonsqs&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)

### Testing & Performance

![JUnit 5](https://img.shields.io/badge/JUnit%205-25A162?style=flat-square&logo=junit5&logoColor=white)
![Mockito](https://img.shields.io/badge/Mockito-78A641?style=flat-square)
![Testcontainers](https://img.shields.io/badge/Testcontainers-17A2B8?style=flat-square)
![JMeter](https://img.shields.io/badge/Apache%20JMeter-D22128?style=flat-square&logo=apachejmeter&logoColor=white)

---

## Engineering Highlights

| **98.0%** | **2.5×** | **100%** | **약 394×** |
|:---:|:---:|:---:|:---:|
| Tomcat 워커 점유 감소 | 처리량 증가 | 중복 메시지 정합성 | 조회 시간 단축 |
| p95 `101 → 2` | `398.6 → 993.7 TPS` | 중복 전달 100건 검증 | `21ms → 0.053ms` |
| 동시 100 · 외부 지연 500ms | 동시 500 · 워커 p95 `200 → 6` | LocalStack + MySQL · 3회 검증 | 51.8만 행 · Warm 조회 |

> 모든 수치는 Aetheria 프로젝트의 로컬 Docker / Testcontainers 기반 재현 측정 결과입니다. 운영 환경의 성능을 의미하지 않으며, 측정 조건과 한계는 각 문서에 정리했습니다.

- [WebClient 외부 호출의 Tomcat 워커 점유 측정](https://github.com/Aetheria-Tech/Aetheria-Service/blob/master/docs/benchmark/01-thread-occupancy.md)
- [동시성 증가에 따른 처리량 측정](https://github.com/Aetheria-Tech/Aetheria-Service/blob/master/docs/benchmark/01b-thread-occupancy-scale.md)
- [SQS 중복 전달 멱등성 검증](https://github.com/Aetheria-Tech/Aetheria-Service/blob/master/docs/benchmark/02-sqs-idempotency-consistency.md)
- [MySQL 인덱스 적용 및 조회 성능 측정](https://github.com/Aetheria-Tech/Aetheria-Service/blob/master/docs/troubleshooting/13-running-art-query-indexes.md)

## Selected Projects

프로젝트를 같은 형식으로 정리했습니다. 각 프로젝트에서 맡은 역할, 핵심 구현, 사용 기술을 동일한 순서로 확인할 수 있습니다.

<table>
  <tr>
    <td>
      <p>
        <img src="https://img.shields.io/badge/PROJECT-01-6475E5?style=flat-square" alt="Project 01" />
        <img src="https://img.shields.io/badge/TEAM_PROJECT-3_members-475569?style=flat-square" alt="Team project" />
        <img src="https://img.shields.io/badge/2025.06-2026.07-334155?style=flat-square" alt="Project period" />
      </p>
      <h3><a href="https://github.com/Aetheria-Tech/Aetheria-Service">Aetheria</a></h3>
      <p><strong>AI 러닝 아트 코스 생성 서비스</strong></p>
      <p>사용자의 요청을 받아 AI 추론을 비동기로 실행하고, 생성 결과를 러닝 코스로 변환해 전달하는 서비스입니다.</p>
      <p><strong>ROLE</strong><br />백엔드 전 영역 단독 설계 및 구현</p>
      <p><strong>TECH STACK</strong><br />
        <img src="https://img.shields.io/badge/Java_17-ED8B00?style=flat-square&logo=openjdk&logoColor=white" alt="Java 17" />
        <img src="https://img.shields.io/badge/Spring_Boot_3.5-6DB33F?style=flat-square&logo=springboot&logoColor=white" alt="Spring Boot 3.5" />
        <img src="https://img.shields.io/badge/JPA-59666C?style=flat-square&logo=hibernate&logoColor=white" alt="JPA" />
        <img src="https://img.shields.io/badge/QueryDSL-0769AD?style=flat-square" alt="QueryDSL" />
        <img src="https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white" alt="MySQL" />
        <img src="https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white" alt="Redis" />
        <img src="https://img.shields.io/badge/AWS-232F3E?style=flat-square&logo=amazonaws&logoColor=white" alt="AWS" />
      </p>
      <p><strong>KEY CONTRIBUTIONS</strong></p>
      <ul>
        <li>SageMaker 비동기 추론부터 S3 결과 저장, SQS 콜백, DB 반영, SSE 알림까지 이어지는 비동기 파이프라인을 구현했습니다.</li>
        <li>SQS 중복 전달과 콜백 경합에 대응하기 위해 멱등 처리와 비관적 락을 적용하고, LocalStack·MySQL Testcontainers로 반복 검증했습니다.</li>
        <li>외부 API 대기 구간에 WebClient를 적용하고, Reactor 체인 내 블로킹 JPA·AWS 호출을 별도 스케줄러로 격리했습니다.</li>
        <li>Redis 기반 Rate Limit, Refresh Token Rotation, 분산 스케줄러 락 등 동시성·장애 대응 로직을 구현했습니다.</li>
      </ul>
      <p>
        <a href="https://github.com/Aetheria-Tech/Aetheria-Service"><img src="https://img.shields.io/badge/Repository-181717?style=flat-square&logo=github&logoColor=white" alt="Repository" /></a>
        <a href="https://github.com/Aetheria-Tech/Aetheria-Service/tree/master/docs"><img src="https://img.shields.io/badge/Benchmark_%26_Notes-475569?style=flat-square&logo=readthedocs&logoColor=white" alt="Benchmark and notes" /></a>
        <img src="https://img.shields.io/github/stars/Aetheria-Tech/Aetheria-Service?style=flat-square&logo=github&label=Stars" alt="Aetheria stars" />
        <img src="https://img.shields.io/github/last-commit/Aetheria-Tech/Aetheria-Service?style=flat-square&logo=git&label=Last%20commit" alt="Aetheria last commit" />
      </p>
    </td>
  </tr>
  <tr>
    <td>
      <p>
        <img src="https://img.shields.io/badge/PROJECT-02-6475E5?style=flat-square" alt="Project 02" />
        <img src="https://img.shields.io/badge/PERSONAL_PROJECT-475569?style=flat-square" alt="Personal project" />
        <img src="https://img.shields.io/badge/2025.04-2025.07-334155?style=flat-square" alt="Project period" />
      </p>
      <h3><a href="https://github.com/Duskafka/Coding-Mate">Coding Mate</a></h3>
      <p><strong>백준 풀이 기록·공유 서비스</strong></p>
      <p>사용자가 알고리즘 풀이를 기록하고 공유할 수 있도록 만든 개인 프로젝트입니다.</p>
      <p><strong>ROLE</strong><br />개인 프로젝트 기획, 백엔드 개발 및 배포 자동화</p>
      <p><strong>TECH STACK</strong><br />
        <img src="https://img.shields.io/badge/Java_17-ED8B00?style=flat-square&logo=openjdk&logoColor=white" alt="Java 17" />
        <img src="https://img.shields.io/badge/Spring_Boot_3.3-6DB33F?style=flat-square&logo=springboot&logoColor=white" alt="Spring Boot 3.3" />
        <img src="https://img.shields.io/badge/Spring_Security-6DB33F?style=flat-square&logo=springsecurity&logoColor=white" alt="Spring Security" />
        <img src="https://img.shields.io/badge/JPA-59666C?style=flat-square&logo=hibernate&logoColor=white" alt="JPA" />
        <img src="https://img.shields.io/badge/QueryDSL-0769AD?style=flat-square" alt="QueryDSL" />
        <img src="https://img.shields.io/badge/Spring_Batch-6DB33F?style=flat-square&logo=spring&logoColor=white" alt="Spring Batch" />
        <img src="https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white" alt="Redis" />
        <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker" />
      </p>
      <p><strong>KEY CONTRIBUTIONS</strong></p>
      <ul>
        <li>이메일 인증 회원가입과 JWT 기반 인증을 구현했습니다.</li>
        <li>Spring Batch로 일간 랭킹을 집계하고 Redis에 캐싱했습니다.</li>
        <li>GitHub Actions를 이용해 빌드, 통합 테스트, Docker 이미지 배포 과정을 자동화했습니다.</li>
      </ul>
      <p>
        <a href="https://github.com/Duskafka/Coding-Mate"><img src="https://img.shields.io/badge/Repository-181717?style=flat-square&logo=github&logoColor=white" alt="Repository" /></a>
        <img src="https://img.shields.io/github/stars/Duskafka/Coding-Mate?style=flat-square&logo=github&label=Stars" alt="Coding Mate stars" />
        <img src="https://img.shields.io/github/last-commit/Duskafka/Coding-Mate?style=flat-square&logo=git&label=Last%20commit" alt="Coding Mate last commit" />
      </p>
    </td>
  </tr>
  <tr>
    <td>
      <p>
        <img src="https://img.shields.io/badge/PROJECT-03-6475E5?style=flat-square" alt="Project 03" />
        <img src="https://img.shields.io/badge/TEAM_PROJECT-475569?style=flat-square" alt="Team project" />
        <img src="https://img.shields.io/badge/2024.10-2024.11-334155?style=flat-square" alt="Project period" />
      </p>
      <h3><a href="https://github.com/Duskafka/code-for-code">CodeForCode</a></h3>
      <p><strong>AI 코딩 테스트 학습 커뮤니티</strong></p>
      <p>코딩 테스트 학습을 돕기 위해 문제 탐색과 AI 기반 문제 생성 기능을 제공하는 팀 프로젝트입니다.</p>
      <p><strong>ROLE</strong><br />백엔드 담당 — 인증, 게시판 API 및 AI 연동 기능 개발</p>
      <p><strong>TECH STACK</strong><br />
        <img src="https://img.shields.io/badge/Java_17-ED8B00?style=flat-square&logo=openjdk&logoColor=white" alt="Java 17" />
        <img src="https://img.shields.io/badge/Spring_Boot-6DB33F?style=flat-square&logo=springboot&logoColor=white" alt="Spring Boot" />
        <img src="https://img.shields.io/badge/Spring_Security-6DB33F?style=flat-square&logo=springsecurity&logoColor=white" alt="Spring Security" />
        <img src="https://img.shields.io/badge/JPA-59666C?style=flat-square&logo=hibernate&logoColor=white" alt="JPA" />
        <img src="https://img.shields.io/badge/QueryDSL-0769AD?style=flat-square" alt="QueryDSL" />
        <img src="https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white" alt="Redis" />
        <img src="https://img.shields.io/badge/Gemini_API-8E75B2?style=flat-square" alt="Gemini API" />
      </p>
      <p><strong>KEY CONTRIBUTIONS</strong></p>
      <ul>
        <li>JWT 기반 인증과 Redis 토큰 저장 기능을 구현했습니다.</li>
        <li>Gemini API를 연동해 주제와 난이도에 따른 코딩 테스트 문제 생성을 구현했습니다.</li>
        <li>QueryDSL 기반 검색·랭킹 조회와 AOP 로깅, 전역 예외 처리를 적용했습니다.</li>
      </ul>
      <p>
        <a href="https://github.com/Duskafka/code-for-code"><img src="https://img.shields.io/badge/Repository-181717?style=flat-square&logo=github&logoColor=white" alt="Repository" /></a>
        <img src="https://img.shields.io/github/stars/Duskafka/code-for-code?style=flat-square&logo=github&label=Stars" alt="CodeForCode stars" />
        <img src="https://img.shields.io/github/last-commit/Duskafka/code-for-code?style=flat-square&logo=git&label=Last%20commit" alt="CodeForCode last commit" />
      </p>
    </td>
  </tr>
</table>

---

## Learning & Notes

- [TroubleShooting](https://github.com/Duskafka/TroubleShooting) — 프로젝트와 학습 과정에서 마주한 DB·Spring Boot 문제와 해결 과정을 기록합니다.
- [TODO-WebFlux](https://github.com/Duskafka/TODO-WebFlux) — Spring WebFlux, R2DBC, SSE, Reactive Programming을 실습합니다.
- [Velog](https://velog.io/@duskafka) — 기술 학습 및 개발 기록

---

<div align="center">

**작동하는 코드에서 멈추지 않고, 왜 그렇게 동작하는지 설명할 수 있는 개발자가 되겠습니다.**

</div>
