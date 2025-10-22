import os
import re


def test_file_download(open_web_page, saby_page_fix, download_dir):
    logger = saby_page_fix.logger

    logger.info(f"\u27A1 Шаг 1. Переход на страницу загрузки")
    saby_page_fix.point_to_download_and_click()
    assert "/download" in saby_page_fix.get_page_url(), "Не удалось выполнить переход на страницу загрузки"

    logger.info(f"\u27A1 Шаг 2. Скачивание файла")
    saby_page_fix.start_download()
    file_downloaded_path = saby_page_fix.wait_for_download(download_dir)
    logger.info(f"Файл загружен: {file_downloaded_path}")

    logger.info(f"\u27A1 Шаг 3. Определение размера файла, указанного на сайте")
    file_size = saby_page_fix.get_size_text()
    match = re.search(r'(\d+,\d+|\d+\.\d+)', file_size)
    assert match, f"Не найден размер файла: {file_size}"
    expected_size = float(match.group(1).replace(',', '.'))
    logger.info(f"Размер, указанный на сайте: {expected_size:.2f} MB")

    logger.info(f"\u27A1 Шаг 4. Определение размера скачанного файла")
    actual_size = os.path.getsize(file_downloaded_path) / (1024 * 1024)
    logger.info(f"Фактический размер: {actual_size:.2f} MB")

    logger.info(f"\u27A1 Шаг 5. Сравнение указанного и фактического размеров файла")
    assert abs(actual_size - expected_size) < 0.5, "Фактический размер файла не совпадает с указанным"

    logger.info(f"\u27A1 Завершение третьего сценария (Загрузка Файла)\n" + "-" * 50)


