"""Page Object do login para o extra com Selenium WebDriver (seção 11 do roteiro).

Contribuição: Luiz Felipe Silva Araujo.
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class LoginPageSelenium:
    """Encapsula os seletores e as ações do login (Navbar + LoginModal) com Selenium."""

    BOTAO_ENTRAR = (By.CSS_SELECTOR, "[data-testid='btn-open-login']")
    MODAL_LOGIN = (By.CSS_SELECTOR, "[data-testid='login-modal-content']")
    CAMPO_USUARIO = (By.CSS_SELECTOR, "[data-testid='input-username']")
    CAMPO_SENHA = (By.CSS_SELECTOR, "[data-testid='input-password']")
    BOTAO_SUBMETER = (By.CSS_SELECTOR, "[data-testid='btn-submit-login']")
    BOTAO_SAIR = (By.CSS_SELECTOR, "[data-testid='btn-logout']")
    MENSAGEM_ERRO = (By.CSS_SELECTOR, "[data-testid='login-error']")

    def __init__(self, driver, base_url, timeout=10):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(driver, timeout)

    def abrir(self):
        self.driver.get(self.base_url)

    def abrir_modal_login(self):
        self.wait.until(EC.element_to_be_clickable(self.BOTAO_ENTRAR)).click()
        return self.wait.until(EC.visibility_of_element_located(self.MODAL_LOGIN))

    def realizar_login(self, usuario, senha):
        campo_usuario = self.wait.until(EC.visibility_of_element_located(self.CAMPO_USUARIO))
        campo_usuario.clear()
        campo_usuario.send_keys(usuario)
        campo_senha = self.driver.find_element(*self.CAMPO_SENHA)
        campo_senha.clear()
        campo_senha.send_keys(senha)
        self.driver.find_element(*self.BOTAO_SUBMETER).click()

    def botao_sair_visivel(self):
        return self.wait.until(EC.visibility_of_element_located(self.BOTAO_SAIR)).is_displayed()

    def mensagem_erro_visivel(self):
        return self.wait.until(EC.visibility_of_element_located(self.MENSAGEM_ERRO)).is_displayed()
