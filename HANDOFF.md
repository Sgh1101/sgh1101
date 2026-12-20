# 인계: Sgh1101 소개 사이트

이 저장소는 "이런 걸 만드는 사람이에요"를 보여 주는 개인 소개 사이트예요. 작품 기록장이 아니에요.
Vercel이 `main` 브랜치를 그대로 배포해요. 빌드 설정은 없고, 저장소에 있는 HTML이 곧 사이트예요.

## 파일

| 파일 | 하는 일 |
|---|---|
| `data/projects.json` | 프로필 문구와 소개할 작품 목록. **고칠 건 거의 다 여기** |
| `build.py` | json을 읽어 `index.html`과 `p/<slug>.html`을 만들어요 |
| `style.css` | 디자인(Apple Developer '디자인' 페이지 참고: 밝은 유리 첫 화면 + 검은 본문, 다크 한 가지, Pretendard 웹 글꼴) |
| `img/<slug>.webp` | 작품 화면 그림. 카드에서는 가로 2 : 세로 1로 위쪽부터 보여요 |
| `index.html`, `p/*.html` | 만들어진 결과물. 손으로 고치지 말고 `python3 build.py`로 다시 만들기 |
| `README.md` | GitHub 프로필에 뜨는 글. 사이트와 상관없음 |

작품 하나의 칸: `slug`(주소 /p/<slug>), `name`, `en`(부제), `img`(화면 그림 설명글. 쓰면 `img/<slug>.webp`가 있어야 해요. 없으면 아이콘이 나와요), `mark`(`build.py`의 `ICONS`에 그린 아이콘이 없을 때 쓰는 글자), `featured`(대표작),
`cat`, `status`(사용 중 · 거의 완성 · 개발 중 · 완성 · 쉬는 중 · 중단), `date`(마지막 작업일), `color`(그라데이션 두 색),
`tagline`(한 줄), `about`(소개), `features`(기능), `how`(동작 원리), `done`(된 것), `todo`(남은 것), `tags`, `site`, `repo`.

## 정해 둔 것 (바꾸려면 사용자에게 물어보기)

- **대표작 3개:** 마노 · 13 · 아트리움. 그 밖에 11개, 모두 14개.
- **넣지 않은 것:** 다른 게임을 본뜨거나 그대로 띄우는 것(Kour 계열, VALORANT 3D, 9만 에이커, kart-game 페이지),
  숙제·타자 자동화 확장(EC_auto, 한컴타자), 빈 저장소, 내용을 확인 못 한 것.
- **비공개로 두는 저장소:** jamkkan, sonbal(마노), mc-eagler-hub, chattttt, chattttt-one 등.
  커밋 기록에 gmail 주소가 있거나 사용자가 비공개를 원했어요. 이런 저장소는 `repo` 칸을 비워요(남에겐 404라서).
- **finger, wifi:** 공개 저장소로 바뀐 걸 확인해서 `repo` 주소를 넣었어요(12/21).
- **사이트 주소를 걸지 않는 것:** chattttt(사용자가 내려 달라고 함), KING(README에 '비공식 시안'), 아트리움·마노의 workers.dev 주소(계정 이름이 보임).
- **공개 페이지에 절대 넣지 않을 것:** 로컬 폴더 경로, 컴퓨터 사용자 이름, 실명, 이메일, 입장 코드·토큰·비밀번호.

## 작품을 더하거나 고칠 때

1. `data/projects.json`을 고쳐요. 설명은 그 작품의 README·코드에서 확인한 사실만 써요. 모르면 비워요.
2. `python3 build.py`
3. 브라우저로 `index.html`과 바뀐 `p/*.html`을 열어 봐요(폭 390px와 1200px).
4. 브랜치 → PR → 사용자가 합치면 Vercel이 자동 배포해요.

## 남은 일

- [ ] 로컬에만 있는 작품 중 보여 줄 만한 것 고르기(로컬 AI 체스, 프리즘홀드, 핀워크, 키즈 단어장, 텐핏 등) → 사용자 확인 뒤 추가
- [x] 화면 그림 7개: 마노 · 13 · 아트리움 · 동해 · 워치 단어장 · 와이파이 비추기 · Brawl Arena (12/21)
- [ ] 나머지 7개 화면 그림(chattttt · 잠깐 · 핑거 리모컨 · Alram Mail · 인스타 저장 · X 다운로더 · AgentNest). 실명이나 대화가 보이면 쓰지 않기
- [x] finger · wifi `repo` 주소 채우기 (12/21)
- [ ] 한 줄 소개(`profile.headline`, `profile.intro`)를 사용자가 원하는 말로 다듬기
- [ ] 커스텀 도메인을 쓸지 사용자에게 묻기
