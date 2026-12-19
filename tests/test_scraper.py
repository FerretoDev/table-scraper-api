from unittest.mock import MagicMock, patch

from app.scraping.scraper import scrape_data


def _cell(text):
    cell = MagicMock()
    cell.text = text
    return cell


def _row(*texts):
    row = MagicMock()
    row.find_elements.return_value = [_cell(t) for t in texts]
    return row


@patch("app.scraping.scraper.webdriver.Chrome")
def test_scrape_data_extracts_table_rows_and_skips_header(mock_chrome):
    driver = mock_chrome.return_value
    header = _row()  # fila de <th>: no tiene <td>
    driver.find_elements.return_value = [header, _row("A", "1"), _row("B", "2")]

    data = scrape_data("https://example.com/tabla")

    driver.get.assert_called_once_with("https://example.com/tabla")
    assert data == [["A", "1"], ["B", "2"]]
    driver.quit.assert_called_once()


@patch("app.scraping.scraper.webdriver.Chrome")
def test_scrape_data_closes_browser_on_error(mock_chrome):
    driver = mock_chrome.return_value
    driver.get.side_effect = RuntimeError("no carga")

    try:
        scrape_data("https://example.com")
    except RuntimeError:
        pass

    driver.quit.assert_called_once()
