# PHINDOL Muse Skills

2026-12-14에 X 글(@edosan_ai)이 소개한 Muse 스킬 7종을 검토해,
원본 코드를 그대로 설치하지 않고 방법론만 안전하게 재구성한 개인 커스텀 스킬 모음이다.
각 스킬의 출처와 라이선스 표기는 해당 `SKILL.md` 안에 남겨 두었다.

## 스킬 목록과 사용법

스킬은 평소엔 보이지 않다가, 아래처럼 말하면 Muse가 알아서 찾아 쓴다.
직접 설치하거나 실행할 필요는 없다.

| 스킬 | 이렇게 말하면 된다 | 상태 |
| --- | --- | --- |
| `parallel_web_research` | "Parallel로 ○○ 검색해서 출처랑 정리해줘" | 키 없이 바로 사용 가능, 실호출 검증 완료 |
| `grok_x_search` | "Grok으로 X에서 ○○ 실시간 반응 찾아줘" | 래퍼만 흡수. 지금은 로그인된 X/Grok으로 처리, CLI는 설치 승인 시 활성화 |
| `ui_ux_pro_max` | "UI/UX Pro Max로 LASER TRACKER 디자인 잡아줘" | Apple 미니멀·화이트톤 취향 우선 규칙 적용 |
| `scrapling_safe_scraping` | "이 공개 페이지에서 ○○ 데이터 수집해줘" | 봇 우회 기능 제외, 공개 페이지 전용 |
| `nuwa_distill` | "멍거 증류해줘" | 인물 사고방식을 스킬로 만드는 메타 스킬 |
| `muse_video_prompt` | "10초 넘는 영상을 구간 나눠서 프롬프트 짜줘" | 확정 제작 조건이 항상 우선 |
| `concat_video_editor` | "이 클립들 이어붙여서 편집해줘" | 앱 없이 ffmpeg로 즉시 편집 |

## 구조

```
skills/
  parallel_web_research/   SKILL.md, skill.yaml
  grok_x_search/           SKILL.md, skill.yaml
  ui_ux_pro_max/           SKILL.md, skill.yaml, data/, scripts/
  scrapling_safe_scraping/ SKILL.md, skill.yaml, scripts/
  nuwa_distill/            SKILL.md, skill.yaml, scripts/
  muse_video_prompt/       SKILL.md, skill.yaml, scripts/
  concat_video_editor/     SKILL.md, skill.yaml, scripts/
```

## 메모

- 개인 취향(디자인 규칙)과 프로젝트 맥락이 일부 들어 있어 **비공개(private) 저장소**를 권장한다.
- API 키·비밀번호·토큰은 포함되어 있지 않다. 키가 필요한 경로는 각 SKILL.md에
  "채팅에 붙여넣지 말 것"으로 명시되어 있다.
- Muse 안에서는 `~/workspace/custom-skills/` 사본이 실제 동작본이고,
  이 저장소는 백업·공유용 스냅샷이다. 스킬을 고치면 양쪽을 함께 갱신한다.
