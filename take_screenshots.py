from playwright.sync_api import sync_playwright
import time

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={'width': 1280, 'height': 800})
        page = context.new_page()

        # Task 3: Admin site
        print("Navigating to admin site...")
        page.goto('http://127.0.0.1:8000/admin/')
        page.fill('input[name="username"]', 'admin')
        page.fill('input[name="password"]', 'admin123')
        page.click('input[type="submit"]')
        time.sleep(1)
        page.screenshot(path='03-admin-site.png')
        print("Admin site screenshot saved as 03-admin-site.png")

        # Create user via registration for the exam
        print("Navigating to registration...")
        page.goto('http://127.0.0.1:8000/onlinecourse/registration/')
        page.fill('input[name="username"]', 'student')
        page.fill('input[name="psw"]', 'student123')
        page.fill('input[name="firstname"]', 'Test')
        page.fill('input[name="lastname"]', 'User')
        page.click('button[type="submit"]')
        time.sleep(1)

        # Go to course details and enroll
        print("Navigating to course details...")
        page.goto('http://127.0.0.1:8000/onlinecourse/1/')
        # Click the Enroll Now button if exists
        try:
            page.click('a.btn-enroll', timeout=3000)
            time.sleep(1)
        except Exception:
            pass

        # Fill out the exam
        print("Filling out the exam...")
        # Check checkboxes for correct answers (based on our dummy data)
        # Assuming choice 1 is "A web framework" and choice 3 is "Python"
        # We'll just check all checkboxes and hopefully pass or we need specific ones
        # Wait, the correct choices are "A web framework" and "Python"
        checkboxes = page.locator('input[type="checkbox"]').element_handles()
        if len(checkboxes) >= 3:
            checkboxes[0].check()  # "A web framework"
            checkboxes[2].check()  # "Python"
        
        page.click('button.btn-submit-exam')
        time.sleep(1)

        # Task 7: Final exam result screenshot
        page.screenshot(path='07-final.png')
        print("Final result screenshot saved as 07-final.png")

        browser.close()

if __name__ == '__main__':
    run()
