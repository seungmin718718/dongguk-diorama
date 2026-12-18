# 동국대학교 서울캠퍼스 3D 디오라마

팔정도와 명진관, 정각원, 중앙도서관, 신공학관을 입체로 둘러볼 수 있는 캠퍼스 모형입니다. WebGL 2를 지원하는 브라우저에서 index.html을 열면 설치 없이 실행됩니다.

[3D 디오라마 열기](https://dongguk-hills.hushedball64.chatgpt.site/) · [2D 캠퍼스 지도 열기](https://dongguk-hills.hushedball64.chatgpt.site/Dongguk-Map.html)

## 둘러보기

- 드래그로 회전하고 마우스 휠이나 두 손가락으로 확대합니다. 오른쪽 버튼을 누른 채 드래그하면 시점을 옮길 수 있습니다.
- 캠퍼스 산책을 누르면 주요 장소를 순서대로 보여줍니다. 계절과 시각을 바꿔 수목과 그림자의 변화를 살펴볼 수 있습니다.
- 등고선 · 지형 단면을 누르면 후문, 만해광장, 팔정도를 직선으로 연결한 추정 표고가 표시됩니다.

## 파일

| 파일 | 내용 |
| --- | --- |
| [index.html](index.html) | 최신 3D 실행 파일 |
| [Dongguk-Terrain.html](outputs/Dongguk-Terrain.html) | 최신 3D 원본 |
| [Dongguk-Map.html](outputs/Dongguk-Map.html) | 학교 지도와 대조할 수 있는 2D 지도 |
| [Dongguk-Seoul.geojson](outputs/Dongguk-Seoul.geojson) | 건물, 광장, 길 등 공간 데이터 |
| [Dongguk.html](outputs/Dongguk.html) | 좌표를 보정하기 전의 초기 시안 |
| [work](work) | 지도 가공, 지형 합성, 출력 및 테스트 코드 |

## 다시 만들기

Python 3.11 이상과 Node.js 20 이상을 권장합니다. 저장소 루트에서 아래 순서로 실행합니다. 원본 지도를 다시 다운로드할 필요가 없습니다.

~~~sh
cd work
python -X utf8 build.py
python -X utf8 assemble.py
node test.cjs
python -c "import shutil; shutil.copyfile('../outputs/Dongguk-Terrain.html','../index.html')"
~~~

test.cjs는 브라우저와 그래픽 API를 모의한 동작 테스트입니다. 실제 렌더링은 브라우저에서 확인하세요.

## 데이터 출처와 해석

- 지도 데이터 © [OpenStreetMap 기여자](https://www.openstreetmap.org/copyright), [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). [BBBike 서울 추출본](https://download.bbbike.org/osm/bbbike/Seoul/)을 가공했습니다. OSM에서 파생한 지도 데이터는 같은 조건으로 제공합니다.
- 건물 명칭 및 위치 대조에 [동국대학교 서울캠퍼스 지도](https://www.dongguk.edu/campus/map/seoul)를 참고했습니다.
- 지형은 [Mapzen Terrain Tiles](https://registry.opendata.aws/terrain-tiles/)의 Skadi N37E126, N37E127 자료를 사용했습니다. 동서 약 25m, 남북 약 31m 간격의 표고를 보간했습니다.
- 학교 공식 서비스가 아닌 개인 제작 모형입니다. 개별 건물의 높이와 외관, 나무 배치에 추정이 포함됩니다. 지형 단면은 실제 보행 경로와 다르며 휠체어 통행 가능 여부나 경사로 안전성 판정에 사용할 수 없습니다.
