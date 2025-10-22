def test_region_change(open_web_page, saby_page_fix):
    logger = saby_page_fix.logger

    logger.info(f"\u27A1 Шаг 1. Открытие меню 'Контакты'")
    saby_page_fix.expand_contact_triangle()

    logger.info(f"\u27A1 Шаг 2. Переход на страницу регионов")
    saby_page_fix.open_regional_menu()

    logger.info(f"\u27A1 Шаг 3. Проверка текущего региона")
    current_region = saby_page_fix.get_region_chooser_text()
    assert current_region, "Домашний регион не определен"

    logger.info(f"\u27A1 Шаг 4. Проверка наличия партнеров выбранного региона")
    assert "Санкт-Петербург" in saby_page_fix.find_partner_text(), "Партнеры домашнего региона не обнаружены"

    logger.info(f"\u27A1 Шаг 5. Открытие меню выбора региона")
    old_url = saby_page_fix.get_page_url()
    saby_page_fix.open_region_choice_menu()

    logger.info(f"\u27A1 Шаг 6. Выбор Камчатского края")
    saby_page_fix.choose_kamchatka()
    saby_page_fix.wait_for_url_change(old_url)

    logger.info(f"\u27A1 Шаг 7. Проверка на изменение региона на странице")
    new_region = saby_page_fix.get_region_chooser_text()
    assert new_region == "Камчатский край", "Камчатский край не выбран"
    assert  new_region != current_region, "Новый регион совпадает со старым"

    logger.info(f"\u27A1 Шаг 8. Проверка на изменение URL страницы")
    assert '41-kamchatskij-kraj' in saby_page_fix.get_page_url(), "URL страницы остался прежним после смены региона"

    logger.info(f"\u27A1 Шаг 9. Проверка на изменение заголовка страницы")
    assert "Камчатский край" in saby_page_fix.title(), "Заголовок сайта не изменил свое значение"

    logger.info(f"\u27A1 Шаг 10. Проверка на изменение списка партнеров")
    assert "Камчатка" in saby_page_fix.find_partner_text(), "Партнеры нового региона не обнаружены"

    logger.info(f"\u27A1 Завершение второго сценария (Смена Региона)\n" + "-" * 50)
