# toolingua.com

多語言工具網站：16 語言法文聽力練習（A1–B2）＋ 10 個計算器（法文數字轉換附唸法、TCF 分數、食譜份量、杯換克、烤箱溫度、烘焙百分比、複利定投、股票攤平、股息殖利率、凱利公式），每個計算器有獨立網址頁。

## 結構

- `public/` — 網站全部靜態檔案（首頁、計算器獨立頁、privacy、about、robots.txt、sitemap.xml、404.html）
- `wrangler.jsonc` — Cloudflare Workers static assets 設定，`assets.directory` 指向 `./public`

## 自動部署（Cloudflare Workers Builds）

1. 把本倉庫推到 GitHub。
2. Cloudflare Dashboard → Workers & Pages → 選現有專案（black-disk-ed0d，綁 toolingua.com）→ Settings → Build → Connect to Git，選這個倉庫與 `main` 分支。
3. Build command 留空（純靜態網站不需建置），Deploy command 用預設 `npx wrangler deploy`，Root directory 用 `/`。
4. 之後每次 push 到 `main`，Cloudflare 會自動部署，toolingua.com 直接換成新版，不用再手動上傳 zip。

注意：`wrangler.jsonc` 的 `name` 必須與 Cloudflare 專案名稱一致，否則會部署成另一個 Worker。

## 本地預覽（選用）

```bash
npx wrangler dev
```
