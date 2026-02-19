from selene import browser, have

request = 'qjenrbvsajonfkvmalsdfvasofv'

def test_search_google(browser_size):
    browser.open('https://google.com')
    browser.element('[name="q"]').type(request).press_enter()
    browser.element('."JPMJ2c"').should(have.text(f'По запросу {request} ничего не найдено'))

def test_search_yandex(browser_size):
    browser.open('https://ya.ru')
    browser.element('[name="text"]').type(request).press_enter()
    browser.element('.EmptySearchResults').should(have.text('Ничего не нашли'))
