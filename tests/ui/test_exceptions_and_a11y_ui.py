from playwright.sync_api import Page, expect

from pages.navbar_component import NavbarComponent
from pages.portfolio_page import PortfolioPage


def test_submissao_formulario_vazio_carteira(logged_page: Page, navbar: NavbarComponent,
                                             portfolio_page: PortfolioPage):
    navbar.navegar_para_carteira()
    total_antes = portfolio_page.total_de_ativos_listados()

    portfolio_page.clicar_adicionar()

    # Os campos do formulário são obrigatórios (atributo required): o próprio navegador
    # bloqueia o envio, então nenhum aporte é criado e a mensagem de validação aparece no campo.
    assert portfolio_page.mensagem_validacao_quantidade() != ""
    assert portfolio_page.total_de_ativos_listados() == total_antes
    expect(portfolio_page.alerta_erro).not_to_be_visible()


def test_tentativa_insercao_aporte_negativo(logged_page: Page, navbar: NavbarComponent,
                                            portfolio_page: PortfolioPage):
    navbar.navegar_para_carteira()
    portfolio_page.cadastrar_aporte(
        ativo="Poupança",
        quantidade="-500.00",
        preco="-1.50",
        dias_inv="30",
        dias_plan="180"
    )
    expect(portfolio_page.alerta_erro).to_be_visible(timeout=5000)


def test_acessibilidade_elementos_interativos(logged_page: Page, navbar: NavbarComponent):
    navbar.navegar_para_carteira()
    expect(navbar.link_carteira).to_be_visible()
