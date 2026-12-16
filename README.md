# 해커의 은신처 - 단어 해독 미션

Streamlit으로 실행하는 간단한 보안 단어 퀴즈 게임입니다.

## 게임 방식
- 총 5문제가 무작위로 출제됩니다.
- 설명을 읽고 정답 단어를 영어 대문자로 입력합니다.
- 정답 1개당 20점이며, 최고 점수는 100점입니다.
- 힌트를 확인해도 점수는 깎이지 않습니다.

## 로컬 실행
```bash
pip install -r requirements.txt
streamlit run app.py
```

## GitHub에 올리기
1. GitHub에서 새 저장소(repository)를 만듭니다.
2. `app.py`, `requirements.txt`, `README.md`를 저장소에 업로드합니다.

## Streamlit 배포
1. https://share.streamlit.io/ 에 접속해 GitHub 계정으로 로그인합니다.
2. **Create app**을 선택합니다.
3. 방금 만든 저장소와 브랜치를 선택합니다.
4. Main file path에 `app.py`를 입력합니다.
5. **Deploy**를 누릅니다.

배포 후 생성된 주소를 방문객에게 공유하면 웹에서 바로 플레이할 수 있습니다.
