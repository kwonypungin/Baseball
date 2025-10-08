import asyncio
from playwright.async_api import async_playwright

async def main():
    """
    이 함수는 Playwright를 사용하여 웹사이트에 자동으로 로그인하는 과정을 보여줍니다.
    """
    async with async_playwright() as p:
        # 1. 브라우저 실행: Chromium 브라우저를 실행합니다. headless=False로 설정하면 브라우저 창이 실제로 열리는 것을 볼 수 있습니다.
        browser = await p.chromium.launch(headless=True)

        # 2. 새 페이지 열기: 브라우저에 새 탭(페이지)을 엽니다.
        page = await browser.new_page()

        # 3. 웹사이트 접속: 지정된 URL로 이동합니다.
        await page.goto("http://quotes.toscrape.com/login")
        print("로그인 페이지에 접속했습니다.")

        # 4. 사용자 이름 입력: 'username' id를 가진 입력 필드를 찾아 사용자 이름을 입력합니다.
        await page.fill("#username", "user")
        print("사용자 이름을 입력했습니다.")

        # 5. 비밀번호 입력: 'password' id를 가진 입력 필드를 찾아 비밀번호를 입력합니다.
        # 실제 사이트에서는 보안을 위해 비밀번호를 코드에 직접 작성하는 것을 피해야 합니다.
        await page.fill("#password", "password")
        print("비밀번호를 입력했습니다.")

        # 6. 로그인 버튼 클릭: 'Login' 텍스트를 가진 버튼을 찾아 클릭합니다.
        await page.click("input[type='submit']")
        print("로그인 버튼을 클릭했습니다.")

        # 7. 스크린샷 촬영: 로그인 후 페이지의 모습을 'login_success.png' 파일로 저장하여 결과를 확인합니다.
        await page.screenshot(path="login_success.png")
        print("로그인 성공 후 화면을 'login_success.png' 파일로 저장했습니다.")

        # 8. 브라우저 종료: 모든 작업을 마친 후 브라우저를 닫습니다.
        await browser.close()

if __name__ == "__main__":
    # 스크립트 실행
    asyncio.run(main())