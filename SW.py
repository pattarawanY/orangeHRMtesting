from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
import time

url = "https://www.saucedemo.com"


# =========================
# DRIVER
# =========================
def open_browser():

    chrome_options = Options()

    # ปิด password popup
    chrome_options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False
        }
    )

    chrome_options.add_argument("--disable-save-password-bubble")
    chrome_options.add_argument("--disable-notifications")
    chrome_options.add_argument("--disable-infobars")
    chrome_options.add_argument("--disable-extensions")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=chrome_options
    )

    driver.maximize_window()

    wait = WebDriverWait(driver, 15)

    driver.get(url)

    return driver, wait

# =========================
# LOGIN
# =========================
def login(driver, wait, username, password):

    user = wait.until(EC.visibility_of_element_located((By.ID,"user-name")))
    pw = driver.find_element(By.ID,"password")

    user.clear()
    pw.clear()

    user.send_keys(username)
    pw.send_keys(password)

    driver.find_element(By.ID,"login-button").click()


# =========================
# ADD PRODUCT
# =========================
def add_backpack(driver,wait):
    wait.until(
        EC.element_to_be_clickable((By.ID,"add-to-cart-sauce-labs-backpack"))
    ).click()


def add_bikelight(driver,wait):
    wait.until(
        EC.element_to_be_clickable((By.ID,"add-to-cart-sauce-labs-bike-light"))
    ).click()

def add_item(driver,wait):
    add_backpack(driver,wait)


# =========================
# OPEN CART
# =========================
def open_cart(driver,wait):

    wait.until(
        EC.element_to_be_clickable((By.CLASS_NAME,"shopping_cart_link"))
    ).click()


# =========================
# CHECKOUT
# =========================
def checkout(driver,wait):

    wait.until(
        EC.element_to_be_clickable((By.ID,"checkout"))
    ).click()

    wait.until(
        EC.visibility_of_element_located((By.ID,"first-name"))
    ).send_keys("John")

    driver.find_element(By.ID,"last-name").send_keys("Tester")
    driver.find_element(By.ID,"postal-code").send_keys("12345")

    driver.find_element(By.ID,"continue").click()

    wait.until(
        EC.element_to_be_clickable((By.ID,"finish"))
    ).click()


# =================================================
# LOGIN TEST
# =================================================

# TC01
try:
    driver,wait = open_browser()
    login(driver,wait,"standard_user","secret_sauce")
    wait.until(EC.url_contains("inventory"))
    print("TC01 PASS")
    time.sleep(2)
    driver.quit()
except:
    print("TC01 FAIL")


# TC02
try:
    driver,wait = open_browser()
    login(driver,wait,"standard_user","wrongpass")

    wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME,"error-message-container"))
    )

    print("TC02 PASS")
    time.sleep(2)
    driver.quit()

except:
    print("TC02 FAIL")


# TC03
try:
    driver,wait = open_browser()
    login(driver,wait,"wronguser","secret_sauce")

    wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME,"error-message-container"))
    )

    print("TC03 PASS")
    time.sleep(2)
    driver.quit()

except:
    print("TC03 FAIL")


# TC04
try:
    driver,wait = open_browser()
    login(driver,wait,"","secret_sauce")

    wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME,"error-message-container"))
    )

    print("TC04 PASS")
    time.sleep(2)
    driver.quit()

except:
    print("TC04 FAIL")


# TC05
try:
    driver,wait = open_browser()
    login(driver,wait,"standard_user","")

    wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME,"error-message-container"))
    )

    print("TC05 PASS")
    time.sleep(2)
    driver.quit()

except:
    print("TC05 FAIL")


# =================================================
# PRODUCT TEST
# =================================================

# TC06
try:
    driver,wait = open_browser()
    login(driver,wait,"standard_user","secret_sauce")
    add_backpack(driver,wait)
    print("TC06 PASS")
    time.sleep(2)
    driver.quit()
except:
    print("TC06 FAIL")


# TC07
try:
    driver,wait = open_browser()
    login(driver,wait,"standard_user","secret_sauce")
    add_backpack(driver,wait)

    wait.until(
        EC.element_to_be_clickable((By.ID,"remove-sauce-labs-backpack"))
    ).click()

    print("TC07 PASS")
    time.sleep(2)
    driver.quit()

except:
    print("TC07 FAIL")


# TC08
try:
    driver,wait = open_browser()
    login(driver,wait,"standard_user","secret_sauce")

    add_backpack(driver,wait)
    add_bikelight(driver,wait)

    print("TC08 PASS")
    time.sleep(2)
    driver.quit()

except:
    print("TC08 FAIL")


# TC09
try:
    driver,wait = open_browser()
    login(driver,wait,"standard_user","secret_sauce")

    wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME,"inventory_list"))
    )

    print("TC09 PASS")
    time.sleep(2)
    driver.quit()

except:
    print("TC09 FAIL")


# TC10
try:
    driver,wait = open_browser()
    login(driver,wait,"standard_user","secret_sauce")

    sort = Select(
        wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME,"product_sort_container"))
        )
    )

    sort.select_by_index(1)

    print("TC10 PASS")
    time.sleep(2)
    driver.quit()

except:
    print("TC10 FAIL")


# =================================================
# CART & CHECKOUT
# =================================================

# TC11
try:
    driver,wait = open_browser()
    login(driver,wait,"standard_user","secret_sauce")

    open_cart(driver,wait)

    wait.until(EC.visibility_of_element_located((By.CLASS_NAME,"cart_list")))

    print("TC11 PASS")
    time.sleep(2)
    driver.quit()

except:
    print("TC11 FAIL")


# TC12
try:
    driver,wait = open_browser()
    login(driver,wait,"standard_user","secret_sauce")

    add_backpack(driver,wait)

    badge = wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME,"shopping_cart_badge"))
    ).text

    if badge == "1":
        print("TC12 PASS")
    else:
        print("TC12 FAIL")

    time.sleep(2)
    driver.quit()

except:
    print("TC12 FAIL")


# TC13
try:
    driver,wait = open_browser()

    login(driver,wait,"standard_user","secret_sauce")

    add_backpack(driver,wait)

    open_cart(driver,wait)

    checkout(driver,wait)

    wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME,"complete-header"))
    )

    print("TC13 PASS")

    time.sleep(2)
    driver.quit()

except:
    print("TC13 FAIL")


# TC14
try:
    driver,wait = open_browser()
    login(driver,wait,"standard_user","secret_sauce")

    add_backpack(driver,wait)
    open_cart(driver,wait)

    wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME,"cart_item"))
    )

    print("TC14 PASS")
    time.sleep(2)
    driver.quit()

except:
    print("TC14 FAIL")


# TC15
try:
    driver,wait = open_browser()

    login(driver,wait,"standard_user","secret_sauce")

    wait.until(
        EC.element_to_be_clickable((By.ID,"react-burger-menu-btn"))
    ).click()

    wait.until(
        EC.visibility_of_element_located((By.ID,"logout_sidebar_link"))
    ).click()

    wait.until(
        EC.url_to_be("https://www.saucedemo.com/")
    )

    print("TC15 PASS")

    time.sleep(2)
    driver.quit()

except:
    print("TC15 FAIL")

# =================================================
# PERFORMANCE TEST
# =================================================

print("\n===== PERFORMANCE TEST =====")

# TC16 Login speed
try:
    driver, wait = open_browser()

    start = time.time()

    login(driver,wait,"standard_user","secret_sauce")

    wait.until(EC.url_contains("inventory"))

    end = time.time()

    t = end-start

    print("TC16 Login time:",round(t,2),"sec")
    print("Status:", "PASS" if t < 4 else "FAIL")

    driver.quit()

except:
    print("TC16 FAIL")


# TC17 Inventory load
try:
    driver, wait = open_browser()

    login(driver,wait,"standard_user","secret_sauce")

    start = time.time()

    wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME,"inventory_list"))
    )

    end = time.time()

    t = end-start

    print("TC17 Inventory load:",round(t,2))
    print("Status:", "PASS" if t < 4 else "FAIL")

    driver.quit()

except:
    print("TC17 FAIL")


# TC18 Add to cart response
try:
    driver, wait = open_browser()

    login(driver,wait,"standard_user","secret_sauce")

    start = time.time()

    add_item(driver,wait)

    wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME,"shopping_cart_badge"))
    )

    end = time.time()

    t = end-start

    print("TC18 Add cart:",round(t,2))
    print("Status:", "PASS" if t < 4 else "FAIL")

    driver.quit()

except:
    print("TC18 FAIL")


# TC19 Cart load speed
try:
    driver, wait = open_browser()

    login(driver,wait,"standard_user","secret_sauce")

    start = time.time()

    open_cart(driver,wait)

    wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME,"cart_list"))
    )

    end = time.time()

    t = end-start

    print("TC19 Cart load:",round(t,2))
    print("Status:", "PASS" if t < 4 else "FAIL")

    driver.quit()

except:
    print("TC19 FAIL")


# TC20 Checkout page load
try:
    driver, wait = open_browser()

    login(driver,wait,"standard_user","secret_sauce")

    add_item(driver,wait)
    open_cart(driver,wait)

    start = time.time()

    wait.until(
        EC.element_to_be_clickable((By.ID,"checkout"))
    ).click()

    wait.until(
        EC.visibility_of_element_located((By.ID,"first-name"))
    )

    end = time.time()

    t = end-start

    print("TC20 Checkout load:",round(t,2))
    print("Status:", "PASS" if t < 4 else "FAIL")

    driver.quit()

except:
    print("TC20 FAIL")


print("\n===== TEST FINISHED =====")