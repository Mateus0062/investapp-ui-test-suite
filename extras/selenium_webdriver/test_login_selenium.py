"""Extra (seção 11 do roteiro): fluxo de login automatizado com Selenium WebDriver.

Contribuição: Luiz Felipe Silva Araujo.
"""
import os

import pytest
from selenium import webdriver

from login_page_selenium import LoginPageSelenium

UI_BASE_URL = os.getenv("UI_BASE_URL", "http://investapp-frontend.s3-website-us-east-1.amazonaws.com")
TEST_USER = os.getenv("TEST_USER")
TEST_PASSWORD = os.getenv("TEST_PASSWORD")


@pytest.fixture
def driver():
    opcoes = webdriver.ChromeOptions()
    opcoes.add_argument("--headless=new")
    opcoes.add_argument("--no-sandbox")
    opcoes.add_argument("--disable-dev-shm-usage")
    opcoes.add_argument("--window-size=1280,720")
    recursos_https = "HttpsUpgrades,HttpsFirstBalancedModeAutoEnable,HttpsFirstModeV2ForEngagedSites"
    opcoes.add_argument(f"--disable-features={recursos_https}")
    navegador = webdriver.Chrome(options=opcoes)
    yield navegador
    navegador.quit()


@pytest.fixture
def login_page(driver):
    return LoginPageSelenium(driver, UI_BASE_URL)


def test_selenium_abre_modal_de_login(login_page):
    login_page.abrir()
    modal = login_page.abrir_modal_login()
    assert modal.is_displayed()


def test_selenium_login_com_sucesso(login_page):
    login_page.abrir()
    login_page.abrir_modal_login()
    login_page.realizar_login(TEST_USER, TEST_PASSWORD)
    assert login_page.botao_sair_visivel()


def test_selenium_login_credenciais_invalidas(login_page):
    login_page.abrir()
    login_page.abrir_modal_login()
    login_page.realizar_login(TEST_USER, "senha_completamente_errada_xyz")
    assert login_page.mensagem_erro_visivel()
