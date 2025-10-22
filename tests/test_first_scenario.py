def test_image_comparison(open_web_page, saby_page_fix, tensor_page_fix):
    logger = saby_page_fix.logger

    logger.info(f"\u27A1 Шаг 1. Открытие сайта")
    saby_page_fix.open_tensor_web_page()
    assert tensor_page_fix.get_page_url() == 'https://tensor.ru/', "URL страницы не соответствует ожиданиям"

    logger.info(f"\u27A1 Шаг 2. Поиск информационного блока")
    tensor_page_fix.scroll_to_strength_info_block()
    tensor_page_fix.wait_strength_block_visible()
    assert tensor_page_fix.get_strength_text() is not None, "Искомый текст не найден"
    assert "Сила в людях" in tensor_page_fix.get_strength_text(), "Текст не соответствует требованиям"

    logger.info(f"\u27A1 Шаг 3. Переход в 'Подробности")
    tensor_page_fix.open_more_info_block()
    assert tensor_page_fix.get_page_url() == 'https://tensor.ru/about', "Переход в подробности неуспешен"

    logger.info(f"\u27A1 Шаг 4. Поиск изображений")
    tensor_page_fix.scroll_to_images()

    logger.info(f"\u27A1 Шаг 5. Сравнение изображений")
    widths, heights = tensor_page_fix.get_image_sizes()
    assert len(set(widths)) == 1, "Ширина не одинаковая"
    assert len(set(heights)) == 1, "Высота не одинаковая"

    logger.info(f"\u27A1 Завершение первого сценария (Проверка изображений)\n" + "-" * 50)