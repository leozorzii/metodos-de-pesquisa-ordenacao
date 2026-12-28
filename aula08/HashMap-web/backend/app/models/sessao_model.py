from dataclasses import dataclass, asdict #converte uma instancia de dataclass em dict

@dataclass
class Sessao:
    numero: str = ""
    session_id: str = ""
    imsi: str = ""
    imei: str = ""
    mcc: str = ""
    mnc: str = ""
    cell_id: str = ""
    lac: str = ""
    bearer: str = ""
    start_time: str = ""
    end_time: str = ""
    duration_s: str = ""
    ip_addr: str = ""
    sip_call_id: str = ""
    codec: str = ""
    bytes_up: str = ""
    bytes_down: str = ""
    lat: str = ""
    lon: str = ""
    encryption: str = ""
    
    def obter_dados(self)-> list:
        """Retorna os atributos em ordem
        """
        return list(asdict(self).values())
    
    def para_dicionario(self)->dict:
        """Converte os dados da sessao para dicionario
        """
        return asdict(self)