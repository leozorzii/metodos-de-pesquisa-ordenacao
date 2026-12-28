from app.models.sessao_model import Sessao



def test_criar_sessao():
     sessao = Sessao(
        numero="5511999999999",
        imsi="724001234567890",
        imei="123456789012345",
        mcc="724",
        mnc="01"
    )
     
     assert sessao.numero == "5511999999999"
     assert sessao.imsi == "724001234567890"
     assert sessao.imei == "123456789012345"
     assert sessao.mcc == "724"
     assert sessao.mnc == "01"
     
def test_campos_vazios():
    sessao = Sessao(numero="5511999999999")
    
    assert sessao.numero == "5511999999999"
    assert sessao.imsi == ""
    assert sessao.imei == ""
    
    
def test_obter_dados():
    sessao = Sessao(numero="5511999999999")
    
    dados = sessao.obter_dados()
    
    assert len(dados) == 20
    assert dados[0] == "5511999999999"
    
    assert isinstance(dados, list)
    assert dados["numero"] == "5511999999999"
    assert len(dados) == 20
    
    