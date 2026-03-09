# 🚀 StockValuationAI Pro - Professional Stock Valuation Platform

**AI-Powered 주식 적정주가 분석 및 포트폴리오 관리 플랫폼**

[English](#english) | [한국어](#korean)

---

## Korean (한국어)

### 📊 프로젝트 개요

StockValuationAI Pro는 다음을 포함하는 **완전한 주식 분석 플랫폼**입니다:

- 💰 **적정주가 분석 (DCF 모델)**: 5-factor 주가 평가
- 🌊 **기술적 신호**: MA, RSI, MACD, 볼린저밴드 + 파동 분류
- 🤖 **AI 애널리스트**: Google Gemini 뉴스 분석 + 신뢰도 평가
- 📈 **포트폴리오 관리**: 실시간 손익 추적
- 📊 **백테스팅**: 과거 신호 성공률 검증
- 🌍 **글로벌 대응**: 한국 + 미국 종목 지원

### ⚡ 빠른 시작

#### 1️⃣ 설치 (5분)

```bash
# 저장소 클론
git clone https://github.com/habaikal/stock-value.git
cd stock-value/StockValuationAI

# Python 패키지 설치
pip install -r requirements.txt

# API 키 설정
cp .env.example .env
# .env 파일에 GOOGLE_API_KEY 추가 (무료: https://aistudio.google.com/apikey)
```

#### 2️⃣ 앱 실행

```bash
# Streamlit으로 실행
streamlit run app.py

# 또는 Docker로 실행
docker-compose up -d
# http://localhost:8501
```

#### 3️⃣ 첫 분석

1. 좌측 사이드바에서 종목 추가 (예: 005930 - 삼성전자)
2. 💰 탭에서 적정주가 분석 보기
3. 🌊 탭에서 기술적 신호 확인
4. 🤖 탭에서 AI 의견 보기

### 📚 문서

| 문서 | 내용 |
|------|------|
| [QUICK_START_KR.md](./StockValuationAI/QUICK_START_KR.md) | 5분 설치 가이드 |
| [USER_GUIDE_KR.md](./StockValuationAI/USER_GUIDE_KR.md) | 완전한 사용 설명서 (초급→고급) |
| [FAQ_KR.md](./StockValuationAI/FAQ_KR.md) | 50개 자주 묻는 질문 답변 |
| [MONETIZATION_GUIDE_KR.md](./StockValuationAI/MONETIZATION_GUIDE_KR.md) | 7개 수익화 모델 (월 최대 405만원) |
| [DEPLOYMENT_GUIDE_KR.md](./StockValuationAI/DEPLOYMENT_GUIDE_KR.md) | Streamlit Cloud/Docker/AWS 배포 |
| [TROUBLESHOOTING_KR.md](./StockValuationAI/TROUBLESHOOTING_KR.md) | 21개 문제 해결 |

### 🎯 핵심 기능

#### 💰 적정주가 분석 (적정가 계산)

```
현재가: 70,000원
적정가: 80,000원 (DCF 모델)
안전마진: +14.3% 🟢
신호: BUY
```

**계산 방식**: 5-factor DCF (할인현금흐름)
- EPS (주당순이익)
- 성장률 (과거 3년 평균)
- 배당금 (향후 10년)
- 위험 프리미엄
- 몬테카를로 시뮬레이션 (5,000회)

#### 🌊 기술적 신호

```
파동 단계: 2단계 중기 (90점)
RSI: 55 (과매수 아님)
MACD: 상승 신호 ✅
볼린저밴드: 중간선 위 (강함)
```

#### 🤖 AI 분석

```
신뢰도: 75%
의견: Buy
근거:
- 실적 호조
- 기술 신호 확인
- 뉴스 긍정적
경고: 시가총액 대비 PE 높음
```

#### 📈 포트폴리오

```
총 자산: 1,050만원
현재 수익: +50만원 (+5%)
매수 이력: 10건
성공률: 70%
```

### 📊 기술 스택

| 계층 | 기술 |
|------|------|
| **Frontend** | Streamlit (웹 UI) |
| **Backend** | Python 3.9+ |
| **Data** | yfinance, FinanceDataReader, pykrx |
| **AI** | Google Gemini 1.5 Flash |
| **Chart** | Plotly (Interactive) |
| **Deploy** | Streamlit Cloud / Docker / AWS |

### 🚀 배포

**가장 빠른 방법 (5분, Streamlit Cloud):**

```bash
# 1. GitHub에 코드 올림 (이미 완료!)
# 2. https://share.streamlit.io 방문
# 3. "New app" → GitHub 저장소 선택
# 4. 배포!
```

**로컬 Docker 실행:**

```bash
docker-compose up -d
# http://localhost:8501
```

자세한 배포 가이드는 [DEPLOYMENT_GUIDE_KR.md](./StockValuationAI/DEPLOYMENT_GUIDE_KR.md) 참고

### 💰 수익화 모델

이 플랫폼으로 다음 7가지 방식으로 수익을 창출할 수 있습니다:

| 모델 | 월 수익 | 난이도 |
|------|--------|--------|
| 개인 투자 | 300만원 | ⭐⭐ |
| YouTube | 500만원 | ⭐⭐⭐ |
| 블로그 | 300만원 | ⭐⭐ |
| 팟캐스트 | 300만원 | ⭐⭐⭐ |
| B2B API | 1,000만원+ | ⭐⭐⭐⭐ |
| 온라인강의 | 280만원 | ⭐⭐⭐ |
| 컨설팅 | 200만원+ | ⭐⭐⭐⭐ |

**Year 1 합계**: 월 110만원 → **Year 3**: 월 405만원
(상세: [MONETIZATION_GUIDE_KR.md](./StockValuationAI/MONETIZATION_GUIDE_KR.md))

### 📋 파일 구조

```
stock-value/
├── StockValuationAI/              # 메인 애플리케이션
│   ├── app.py                     # Streamlit 메인 앱
│   ├── requirements.txt           # Python 패키지
│   ├── config.py                  # 설정
│   ├── data_collector.py          # 데이터 수집
│   ├── stock_manager.py           # 종목 관리
│   ├── valuation_engine.py        # DCF 적정주가 계산
│   ├── wave_analyzer.py           # 파동 분석
│   ├── ai_analyst.py              # AI 분석
│   ├── portfolio_manager.py       # 포트폴리오 관리
│   ├── backtest_engine.py         # 백테스팅
│   │
│   ├── Dockerfile                 # Docker 설정
│   ├── docker-compose.yml         # 컨테이너 오케스트레이션
│   ├── deploy.sh                  # 자동 배포 (Mac/Linux)
│   ├── deploy.bat                 # 자동 배포 (Windows)
│   │
│   └── 📚 문서들 (한국어)
│       ├── QUICK_START_KR.md
│       ├── USER_GUIDE_KR.md
│       ├── FAQ_KR.md
│       ├── MONETIZATION_GUIDE_KR.md
│       ├── DEPLOYMENT_GUIDE_KR.md
│       ├── TROUBLESHOOTING_KR.md
│       ├── DEPLOYMENT_CHECKLIST_KR.md
│       └── GUIDE_INDEX_KR.md
│
└── README.md (this file)
```

### 🔧 시스템 요구사항

- **Python**: 3.9+
- **메모리**: 1GB+ (권장 2GB)
- **인터넷**: 데이터 수집용
- **API 키**: Gemini (무료)

### ⚠️ 주의사항

```
⚠️ 이 플랫폼은 분석 도구일 뿐입니다
  → 투자 권고가 아닙니다
  → 손실 가능성이 있습니다
  → 투자는 자신의 판단으로!

✅ 적절한 사용법:
  → 분석 참고 자료로만 사용
  → 다른 자료와 함께 검토
  → 충분한 공부 후 투자
  → 자신이 이해하는 종목만 투자
```

### 🎓 학습 경로 (초보자 권장)

```
Day 1 (5분):   QUICK_START_KR.md 읽고 앱 설치
Day 2 (30분):  USER_GUIDE 초급 + FAQ Q1-10
Day 3-7 (3시간): USER_GUIDE 중급 + 포트폴리오 구성
Week 2-4 (6시간): USER_GUIDE 고급 + 실제 투자

Month 2+: MONETIZATION_GUIDE로 수익화 시작!
```

### 📞 지원

문제가 발생하면:
1. [TROUBLESHOOTING_KR.md](./StockValuationAI/TROUBLESHOOTING_KR.md) 확인 (21개 문제 해결)
2. [FAQ_KR.md](./StockValuationAI/FAQ_KR.md) 검색 (50개 질문 답변)
3. GitHub Issues 등록

### 📈 버전 이력

- **v1.0** (2026-03-10): 초기 공개
  - 5-factor DCF 적정주가 분석
  - 기술적 지표 + AI 분석
  - 포트폴리오 + 백테스팅
  - Streamlit Cloud / Docker 배포

### 📄 라이선스

MIT License - 자유롭게 사용, 수정, 배포 가능

### 🙏 참고

- yfinance: Yahoo Finance 데이터
- FinanceDataReader: 한국 주식 데이터
- pykrx: 한국거래소 API
- Google Gemini: AI 분석
- Streamlit: 웹 프레임워크

---

## English

### 📊 Project Overview

StockValuationAI Pro is a **comprehensive stock analysis platform** featuring:

- 💰 **Fair Value Analysis (DCF Model)**: 5-factor valuation
- 🌊 **Technical Signals**: MA, RSI, MACD, Bollinger Bands + Wave Classification
- 🤖 **AI Analyst**: Google Gemini news analysis + credibility scoring
- 📈 **Portfolio Management**: Real-time P&L tracking
- 📊 **Backtesting**: Historical signal validation
- 🌍 **Global Support**: Korean + US stocks

### ⚡ Quick Start

#### 1️⃣ Installation (5 minutes)

```bash
git clone https://github.com/habaikal/stock-value.git
cd stock-value/StockValuationAI
pip install -r requirements.txt

# Set up API key
cp .env.example .env
# Add GOOGLE_API_KEY to .env (free: https://aistudio.google.com/apikey)
```

#### 2️⃣ Run

```bash
streamlit run app.py
# Or: docker-compose up -d
```

#### 3️⃣ First Analysis

1. Add a stock ticker (e.g., 005930 - Samsung)
2. View fair value analysis in 💰 tab
3. Check technical signals in 🌊 tab
4. See AI opinion in 🤖 tab

### 🎯 Key Features

**Fair Value Analysis**: DCF-based stock valuation with 5,000 Monte Carlo simulations

**Technical Analysis**: MA, RSI, MACD, Bollinger Bands + Wave classification

**AI Analysis**: Gemini-powered news analysis with credibility score

**Portfolio Tracking**: Monitor your holdings and performance

**Backtesting**: Validate trading signals historically

### 📚 Documentation

All documentation is in Korean. English translations coming soon.

- [QUICK_START_KR.md](./StockValuationAI/QUICK_START_KR.md): 5-minute setup
- [USER_GUIDE_KR.md](./StockValuationAI/USER_GUIDE_KR.md): Complete guide (beginner→advanced)
- [FAQ_KR.md](./StockValuationAI/FAQ_KR.md): 50 Q&A
- [MONETIZATION_GUIDE_KR.md](./StockValuationAI/MONETIZATION_GUIDE_KR.md): 7 revenue models
- [DEPLOYMENT_GUIDE_KR.md](./StockValuationAI/DEPLOYMENT_GUIDE_KR.md): Cloud deployment

### 🚀 Deploy

**Streamlit Cloud (Free, 5 minutes):**
1. Go to https://share.streamlit.io
2. "New app" → Select this GitHub repo
3. Deploy!

**Docker (Local):**
```bash
docker-compose up -d
# http://localhost:8501
```

### 📊 Tech Stack

- **Frontend**: Streamlit (responsive web UI)
- **Backend**: Python 3.9+
- **Data**: yfinance, FinanceDataReader, pykrx
- **AI**: Google Gemini 1.5 Flash
- **Charts**: Plotly (interactive)
- **Deploy**: Streamlit Cloud / Docker / AWS

### 💰 Monetization

7 revenue models included (see [MONETIZATION_GUIDE_KR.md](./StockValuationAI/MONETIZATION_GUIDE_KR.md)):

- Personal investing: $3,000/month
- YouTube: $5,000/month
- Blog: $3,000/month
- Podcast: $3,000/month
- B2B API: $10,000+/month
- Online courses: $2,800/month
- Consulting: $2,000+/month

**Year 1 total**: ~$1,100/month → **Year 3**: ~$4,050/month

### ⚠️ Disclaimer

This is an **analysis tool**, not financial advice. Do your own research before investing. Past performance does not guarantee future results.

### 📞 Support

1. Check [TROUBLESHOOTING_KR.md](./StockValuationAI/TROUBLESHOOTING_KR.md) (21 Problems)
2. Search [FAQ_KR.md](./StockValuationAI/FAQ_KR.md) (50 Q&As)
3. Open GitHub Issues

### 📄 License

MIT License - Free to use, modify, and distribute

---

## 🎉 Success!

Your StockValuationAI Pro is now live on GitHub!

**Next steps:**
1. ⭐ Star this repo if you find it useful!
2. 📖 Read the documentation (Korean)
3. 🚀 Deploy to Streamlit Cloud or Docker
4. 💰 Start collecting data and monetizing

**Happy investing! 📈💪**

---

**Created with ❤️ for stock investors worldwide**
