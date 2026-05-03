# Quickstart Guide
# 快速入門指南

Get LLMShield running locally in about 30 minutes.
在本機約 30 分鐘內運行 LLMShield。

> **Note / 注意:** This guide covers setup only. To use the framework, you must read the source code in `backend/attacks/` and `scanner-rust/src/`. We intentionally do not provide attack payload examples.
>
> 本指南僅涵蓋設定。要使用此框架，您必須閱讀 `backend/attacks/` 與 `scanner-rust/src/` 中的原始碼。我們刻意不提供攻擊載荷範例。

---

## Prerequisites / 前置需求

| Tool | Version | Purpose |
|------|---------|---------|
| Python | 3.10+ | Backend |
| Rust | 1.75+ | Scanner engine |
| Node.js | 18+ | Frontend |
| Docker | Latest | Orchestration |

> If you have Anaconda, you can use a conda environment for Python.
>
> 如果您有 Anaconda，可以使用 conda 環境執行 Python。

---

## Step 1 — Get an LLM API Key
## 步驟 1 — 取得 LLM API 金鑰

LLMShield supports any LLM provider with a public API. For initial setup, [Google AI Studio](https://aistudio.google.com/app/apikey) provides a free tier.

LLMShield 支援任何具備公開 API 的 LLM 供應商。初始設定時，[Google AI Studio](https://aistudio.google.com/app/apikey) 提供免費方案。

> Use the API key only against models you are authorized to test (typically: your own deployments using that API).
>
> 僅對您獲授權測試的模型使用 API 金鑰（通常是：您自己使用該 API 的部署）。

---

## Step 2 — Configure Environment
## 步驟 2 — 設定環境

```bash
cp .env.example .env
```

Open `.env` and fill in the required values. Other defaults work for local development.

開啟 `.env` 並填入所需值。其他預設值適用於本機開發。

> ⚠️ **Never commit your `.env` file to Git.** It contains secrets.
>
> ⚠️ **切勿將 `.env` 檔案提交到 Git。** 它包含機密資訊。

---

## Step 3 — Install Backend Dependencies
## 步驟 3 — 安裝後端依賴

```bash
pip install -r backend/requirements.txt
```

Verify the setup:
驗證設定：

```bash
python -m tests.python.test_setup
```

Expected output: `4/4 tests passed`.
預期輸出：`4/4 tests passed`。

---

## Step 4 — Build the Rust Scanner
## 步驟 4 — 建置 Rust 掃描器

```bash
cd scanner-rust
cargo build --release
```

> First build downloads ~500 MB of dependencies and takes 10–15 minutes.
>
> 首次建置會下載約 500 MB 依賴，耗時 10–15 分鐘。

Run the unit tests to verify the build:
執行單元測試以驗證建置：

```bash
cargo test --release
```

---

## Step 5 — Install Frontend Dependencies
## 步驟 5 — 安裝前端依賴

```bash
cd frontend
npm install
```

This generates `package-lock.json`, which is required for Docker builds.
這會生成 `package-lock.json`，Docker 建置所需。

---

## Step 6 — Run with Docker
## 步驟 6 — 使用 Docker 執行

From the project root:
從專案根目錄：

```bash
docker-compose up -d
```

> First build takes 15–25 minutes. Subsequent runs start in seconds.
>
> 首次建置耗時 15–25 分鐘。後續執行只需幾秒。

Check that all four containers are running:
檢查所有四個容器是否運行：

```bash
docker-compose ps
```

You should see `llmshield-postgres`, `llmshield-redis`, `llmshield-backend`, and `llmshield-frontend`.

您應該看到 `llmshield-postgres`、`llmshield-redis`、`llmshield-backend`、`llmshield-frontend`。

---

## Step 7 — Open the Dashboard
## 步驟 7 — 開啟儀表板

| Service | URL |
|---------|-----|
| Frontend / 前端 | http://localhost:3000 |
| API Docs / API 文件 | http://localhost:8000/docs |

The Swagger UI at `/docs` is self-documenting. To use the audit endpoints, refer to the request schemas there.

`/docs` 的 Swagger UI 具備自我文件說明功能。要使用稽核端點，請參考其中的請求格式。

---

## Troubleshooting / 疑難排解

### Rust build fails with PyO3 error
### Rust 建置因 PyO3 錯誤失敗

Set environment variables to point to your Python interpreter:
設定環境變數指向您的 Python 直譯器：

```powershell
# Windows PowerShell
$env:PYO3_PYTHON = "path\to\python.exe"
$env:PYO3_USE_ABI3_FORWARD_COMPATIBILITY = "1"
```

### Frontend Docker build fails on `npm ci`
### 前端 Docker 建置在 `npm ci` 失敗

Run `npm install` inside `frontend/` first to generate `package-lock.json`.
先在 `frontend/` 目錄內執行 `npm install` 生成 `package-lock.json`。

### Backend Pydantic validation error for extra `.env` fields
### 後端 Pydantic 對多餘 `.env` 欄位的驗證錯誤

Ensure your `.env` keys match the Settings schema in `backend/core/config.py`. Adjust the schema if you add new keys.

確保您的 `.env` 鍵與 `backend/core/config.py` 中的 Settings schema 相符。新增鍵時請調整 schema。

### Port already in use
### 連接埠已被使用

Find and stop the conflicting process:
找出並停止衝突的程序：

```powershell
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

---

## Stopping Services
## 停止服務

```bash
docker-compose down            # Stop containers / 停止容器
docker-compose down -v         # Stop and remove volumes / 停止並移除資料卷
```

---

## Next Steps / 後續步驟

- Read [README.md](README.md) for project overview
- Read [ROADMAP.md](ROADMAP.md) for the development plan
- Explore the source code to understand how tests are structured

- 閱讀 [README.md](README.md) 了解專案概覽
- 閱讀 [ROADMAP.md](ROADMAP.md) 了解開發計畫
- 探索原始碼以了解測試的組織結構

---

## Need Help? / 需要協助？

Open an issue on GitHub with:
在 GitHub 上開啟 issue 並提供：

- The step where you got stuck / 卡住的步驟
- The full error message / 完整錯誤訊息
- Your OS and tool versions / 您的作業系統與工具版本
