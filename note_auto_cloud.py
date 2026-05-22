import asyncio
import os
from playwright.async_api import async_playwright

async def post_to_note(email, password, title, content):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context()
        page = await context.new_page()
        try:
            await page.goto("https://note.com/login")
            await page.fill('input[name="email"]', email)
            await page.fill('input[name="password"]', password)
            await page.click('button[type="submit"]')
            await page.wait_for_url("https://note.com/", timeout=60000)
            await page.goto("https://note.com/notes/new")
            await page.fill('.p-articleEditor__title textarea', title)
            await page.click('.p-articleEditor__body')
            await page.keyboard.type(content)
            await page.click('button:has-text("公開設定")')
            await page.wait_for_selector('button:has-text("投稿する")')
            print(f"記事『{title}』の下書き作成が完了しました。")
        except Exception as e:
            print(f"エラー: {e}")
        finally:
            await browser.close()

async def main():
    EMAIL = os.getenv("NOTE_EMAIL")
    PASSWORD = os.getenv("NOTE_PASSWORD")
    if not EMAIL or not PASSWORD:
        print("環境変数が設定されていません。")
        return
    # リポジトリ内の記事ファイルを読み込む
    with open("note_article.md", "r") as f:
        lines = f.readlines()
        title = lines[0].replace("# ", "").strip()
        content = "".join(lines[1:])
    await post_to_note(EMAIL, PASSWORD, title, content)

if __name__ == "__main__":
    asyncio.run(main())
