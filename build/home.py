"""홈 화면에만 쓰는 내용. 글을 고치려면 여기서 고치고 build.py를 다시 돌린다."""
EMAIL = 'margaretkong3133@gmail.com'
LINKEDIN = 'https://www.linkedin.com/in/%EA%B3%B5%EC%97%B0%EC%88%98-yeonsoo-kong-9036b52aa'
GITHUB = 'https://github.com/oliviayeonsoo'
BOOKING = 'https://calendar.app.google/R2SE1XGLbSVS62XC9'

MENU = [
    ('기업 및 기관', 'work', [('카카오뱅크 & 케이뱅크', 'bank-idea'), ('LG생활건강', 'moss-plate'), ('서울특별시', 'universal-seoul'), ('Deloitte', 'deloitte'), ('LG전자', 'lg-esg'), ('Shopl&Company', 'shopl'), ('조선일보', 'chosun'), ('아산나눔재단', 'majungmul')]),
    ('아나운서 및 통역', 'stage', [('2026 개천절 경축식 통역', 'national-foundation-day'), ('서울국제무용콩쿠르', 'dance-competition'), ('G-Connect Day', 'g-connect-day'), ('Sustainable High City Tech Tokyo', 'tokyo-itamae'), ('아시안리더십컨퍼런스', 'asian-leadership')]),
    ('학술 연구', 'research', [('Supply Chain Optimization', 'supply-chain-risk'), ('Big Data Analysis', 'cosmetic-reports'), ('Human-Computer Interaction', 'tilt-scroll'), ('Quality Engineering', 'ritz-carlton')]),
]

LOGOS = [('lghh', 'LG생활건강', 130, 26), ('kakaobank', '카카오뱅크', 109, 24), ('kbank', '케이뱅크', 90, 22), ('lge', 'LG전자', 95, 26), ('seoul', '서울특별시', 106, 30), ('asan', '아산나눔재단', 123, 24), ('shopl', 'Shopl&Company', 162, 13), ('deloitte', 'Deloitte', 104, 20), ('chosun', '조선일보', 100, 30), ('seoultech', '서울과학기술대학교', 143, 23)]

# 책: 표지 색, 글자 색, 표지 그림, 표지 제목, 표지 부제, 설명 제목, 맡은 일과 날짜
BOOKS = {
    '이끼 플레이트': ('#23291f', '#ffe11a', 'cover-moss', '이끼 플레이트', 'LG생활건강 그린밸류 YOUTH 5기', '이끼 플레이트', '팀장. 기획, 웹게임 개발, 외부 협력\n2026.03 ~ 2026.10, 기후환경에너지부 장관상(우수상)'),
    '쌍곡 줍줍대여소': ('#f9df6d', '#1d5a1d', 'cover-jupjup', '쌍곡 줍줍대여소', 'LG생활건강 그린밸류 YOUTH 5기', '쌍곡 줍줍대여소', '팀장. 일정 관리, 배너 디자인, 부스 운영\n2026.08, 국립공원 2027년 신규 자원봉사 프로그램 채택'),
    '카카오뱅크 & 케이뱅크': ('#ffffff', '#444444', 'cover-bank', '이 월급도\n통역이 되나요?', '카카오뱅크 & 케이뱅크', '카카오뱅크 & 케이뱅크', '이 월급도 통역이 되나요?\n2026.12, 대상'),
    'LG전자 ESG 아카데미 11기': ('#435a86', '#ffffff', 'cover-lge', 'LG전자 ESG\n아카데미 11기', 'LG전자', 'LG전자 ESG 아카데미 11기', '소비자 조사, 리서치, SNS 콘텐츠 제작\n2025.02 ~ 2025.07, 종합 최우수상, 종합 최우수 활동자'),
    'Universal Seoul': ('#1b2438', '#ffe11a', 'cover-seoul', 'Universal Seoul', '서울특별시 빅데이터 활용 경진대회', 'Universal Seoul', '논리 구조 설계, 발표자료 제작 전담\n2026.07, 특별상 (4위)'),
    '마중물': ('#0c0c0c', '#25e05f', 'cover-majungmul', '마중물', '아산두어스 창업 부트캠프 1기', '마중물', 'UX/UI 기획, 와이어프레임 설계\n2024.01, 최우수상'),
    'Shopl&Company 인턴': ('#b5213f', '#ffffff', 'cover-shopl', 'Shopl&Company\n인턴', '비즈니스팀', 'Shopl&Company 인턴', '글로벌 SaaS 콘텐츠 운영, 영·일·스페인어 현지화\n2025.01 ~ 2025.02'),
    'Team Elliott': ('#ff6a2b', '#111111', '', 'Team Elliott', '고려대학교 스타트업 캠퍼스타운', 'Team Elliott', '마케팅 디렉터\n2024.05 ~ 2024.09'),
    '서울런 멘토': ('#f3b8cf', '#5a1033', '', '서울런 멘토', '서울런', '서울런 멘토', '영어 학습 멘토\n2024.03 ~ 2025.01'),
    '국제학생회': ('#2f7d5b', '#ffffff', '', '국제학생회', '서울과학기술대학교', '국제학생회', '교류 프로그램 운영\n2023.06 ~ 2023.12'),
    '개천절 경축식 통역': ('#d8362a', '#ffffff', '*EN', '개천절 경축식 통역', '제4358주년, 정부 공식 행사', '개천절 경축식 통역', '영어 통역 봉사\n2026.10'),
    '서울국제무용콩쿠르': ('#7a4fa3', '#ffffff', '*EN', '서울국제무용콩쿠르', '제23회 본선', '서울국제무용콩쿠르', '영어 아나운서\n2026.07'),
    'G-Connect Day': ('#9fc7ea', '#0e2f52', '*JP', 'G-Connect Day', '경기창업 스타트업캠퍼스', 'G-Connect Day', '일본어 아나운서\n2026.07'),
    'SusHi Tech Tokyo': ('#f08fa5', '#4a0f20', '*JP', 'SusHi Tech Tokyo', 'Deloitte 이타마에', 'SusHi Tech Tokyo', 'Student Volunteer\n2026.05'),
    '아시안리더십컨퍼런스': ('#4a2f86', '#ffffff', 'cover-alc', '아시안리더십\n컨퍼런스', '조선일보', '아시안리더십컨퍼런스', '현장 서포터즈, 홍보 콘텐츠 제작\n2024.05'),
    '나침반': ('#c3d8fb', '#1450b8', 'cover-risk', 'Predicting Cross-Border\nE-Commerce Sales Declines\nunder Supply Chain Risk', '서울과기대 GTM 전공\n비즈니스모델 경진대회 장려상', 'Supply Chain Risk', '기획, XGBoost 모델, 화면 설계와 구현\n2026.11, 장려상'),
    '화장품 부작용 신고 분석': ('#143a63', '#ffffff', 'cover-cosmetic', '화장품 부작용\n신고 분석', '산업공학통계 + 개인 연구', '화장품 부작용 신고 분석', '총괄. 데이터 수집, 전처리, 분석, 시각화\n2026.11'),
    '누워서 기울여 넘기기': ('#08b85a', '#04260f', 'cover-tilt', '누워서 기울여\n넘기기', 'HCI + 개인 연구', '누워서 기울여 넘기기', '소프트웨어 구현, 실험 데이터 분석\n2026.11'),
}

PROFILE = [
    ('소속', '6', [('LG생활건강', 'ESG 프로젝트', '2026.03 ~ 10'), ('LG전자 ESG 대학생 아카데미 11기', '', '2025.02 ~ 07'), ('Shopl&Company 비즈니스팀', '인턴', '2025.01 ~ 02'), ('서울런', '멘토', '2024.03 ~ 2025.01'), ('Team Elliott', '마케팅 디렉터', '2024.05 ~ 09'), ('국제학생회', '', '2023.06 ~ 12')]),
    ('수상', '11', [('대상', '카카오뱅크/케이뱅크 사장님을 위한 금융아이디어', '2026.12'), ('기후환경에너지부 장관상', 'LG생활건강 그린밸류 YOUTH 5기', '2026.11'), ('장려상', '서울과기대 GTM 전공 비즈니스모델 경진대회', '2026.11'), ('특별상 (4위)', '서울시 빅데이터 활용 경진대회', '2026.07'), ('종합 최우수상', 'LG전자 ESG 아카데미 11기', '2025.07'), ('종합 최우수 활동자', 'LG전자 ESG 아카데미 11기', '2025.07'), ('5월 우수상', 'LG전자 ESG 아카데미 11기', '2025.05'), ('4월 우수상', 'LG전자 ESG 아카데미 11기', '2025.04'), ('장려상', '고려대 SW 창업 아이디어 공모전', '2024.11'), ('최우수상', '아산나눔재단 두어스 부트캠프 1기', '2024.01'), ('장려상', '서울과기대 핀테크 BM 공모전', '2023.06')]),
    ('학교, 어학', '', [('서울과학기술대학교', '학점 4.3 / 4.5', ''), ('기술경영대학 GTM 전공', '', '2023.02 ~'), ('산업공학과 복수전공', '', '2024.02 ~'), ('TOEIC 915', '영어 회화 (상)', ''), ('JLPT N3', '일본어 회화 (중)', '')]),
    ('주력 도구', '7', [('Python, R, SQL', '', ''), ('Figma, Webflow', '', ''), ('Git, Notion', '', '')]),
]

# 커튼: 주소, 색, 글자 색, 그림, 회사, 프로젝트, 제목, 한 줄 요약, 수상
CURTAIN = [
    ('bank-idea', '#dedcd5', '#3a3936', 'cover-bank', '카카오뱅크 & 케이뱅크', '금융 아이디어 공모전', '이 월급도 통역이 되나요?', '급여 이체 한 번으로 외국인 직원에게 모국어 명세서까지 보내는 은행 앱 서비스', '🏆 대상'),
    ('moss-plate', '#cfd6bd', '#37412d', 'cover-moss', 'LG생활건강', '그린밸류 유스 5기', '이끼 플레이트', '세면대 옆 이끼에 손을 털게 해 핸드타월 사용량을 27.4% 줄인 그린 넛지', '🏆 기후환경에너지부 장관상'),
    ('jupjup-rental', '#f7e8a8', '#4a4a2c', 'cover-jupjup', 'LG생활건강', '그린밸류 유스 5기', '쌍곡 줍줍대여소', '편의물품을 빌려주고 피서객이 10분간 계곡 쓰레기를 줍게 한 대여소', '🤝 속리산 국립공원 공식 봉사활동 프로그램 채택 (2027~)'),
    ('universal-seoul', '#cdcbe1', '#3a3954', 'cover-seoul', '서울특별시', '빅데이터 활용 경진대회', 'Universal Seoul', '장애인 콜택시 수요를 분석해 대기시간을 줄일 마이크로 허브 20곳을 제안', '🏆 특별상 (4위)'),
    ('lg-esg', '#c5d2e7', '#33415a', 'cover-lge', 'LG전자', '대학생 ESG 아카데미 11기', 'ESG 대학생 아카데미 11기', '세탁 미세섬유부터 폐섬유까지, ESG 문제를 조사하고 직접 실행', '🏆 종합 최우수상, 종합 최우수 활동자'),
    ('majungmul', '#c2e0cc', '#2e4838', 'cover-majungmul', '아산나눔재단', '아산두어스 대학생 창업 부트캠프', '마중물', '귀농 유형과 지역을 물어 맞는 작물을 추천하고, 정착까지 돕는 귀농 플래너', '🏆 최우수상'),
]
ETC = [('deloitte', 'Deloitte', 'student volunteer, 2026.05'), ('shopl', 'Shopl&Company', '글로벌 콘텐츠 인턴, 2025.01 – 02'), ('chosun', '조선일보', '현장 서포터즈, 2024.05')]

# 첫마디: 주소, 사진(없으면 색 판), 큰 이름, 언어, 이름, 주최, 역할과 날짜
EVENTS = [
    ('national-foundation-day', '', 'National Foundation\nDay Ceremony', 'en', '2026 개천절 경축식 통역', '정부 공식 행사 (행정부 주최)', '통역 봉사, 2026.10'),
    ('dance-competition', 'event-dance', 'Seoul International\nDance Competition', 'en', '서울국제무용콩쿠르', '', '본선 아나운서, 2026.07'),
    ('g-connect-day', 'event-gconnect', 'G-コネクトデー', 'ja', 'G-Connect Day', '', '아나운서, 2026.07'),
    ('tokyo-itamae', 'event-tokyo', 'スシテック東京 2026', 'ja', 'Sustainable High City Tech Tokyo', '', '현장 운영, 2026.05'),
    ('asian-leadership', 'event-alc', 'Asian Leadership\nConference', 'en', '아시안리더십컨퍼런스', '', '해외 연사 응대, 콘텐츠 제작, 2024.05'),
]
RESEARCH = [
    ('Supply Chain Optimization', [('supply-chain-risk', '#84a6e0', 'Predicting Cross-Border E-Commerce Sales Declines under Supply Chain Risk'), ('mytra-warehouse', '#8a7fe0', 'Redesigning Warehouse Material Flow: A Case Study of Mytra')]),
    ('Big Data Analysis', [('cosmetic-reports', '#4a6888', 'Analyzing Report Volume and Severity in FDA Cosmetic Adverse Event Reports')]),
    ('Human-Computer Interaction', [('tilt-scroll', '#4cb97f', 'Evaluating Adaptive Tilt Scrolling against Thumb Swiping While Lying Down')]),
    ('Quality Engineering', [('ritz-carlton', '#b39a86', 'Managing Service Quality with Defect Data: A Case Study of The Ritz-Carlton')]),
]
# 화면에는 안 나오고 링크 미리보기와 검색 결과에만 쓰는 설명
META = {'supply-chain-risk': '어느 나라에 팔면 안전한지 점수로 비교', 'cosmetic-reports': '신고가 많으면 위험한 화장품인지 확인', 'tilt-scroll': '엄지 대신 손목으로 넘길 수 있는지 실험', 'mytra-warehouse': '공급사슬관리 팀 프로젝트', 'ritz-carlton': '품질공학 개인 과제'}
# 왼쪽 목록에 따로 없는 상세: 어느 항목에 속하는지
UNDER = {'jupjup-rental': 'moss-plate', 'mytra-warehouse': 'supply-chain-risk'}
PHOTOS = {'dance-competition': 'event-dance', 'g-connect-day': 'event-gconnect', 'tokyo-itamae': 'event-tokyo', 'asian-leadership': 'event-alc'}
