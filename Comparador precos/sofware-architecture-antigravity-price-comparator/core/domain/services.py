import re

class ProductDomainService:
    @staticmethod
    def normalize_product_variant(title: str, category: str) -> str:
        """
        Deduze qual é o modelo base (Variação) do produto baseado no título e categoria.
        Isola as variações exatas solicitadas no Domínio.
        Suporta PlayStation e Xbox.
        """
        t = title.lower()
        
        if category == "Consoles":
            # ── Xbox Consoles ──
            if "xbox series x" in t or "x-box series x" in t or "x box" in t and "series x" in t:
                if "digital" in t or "all digital" in t or "all-digital" in t:
                    return "Console Xbox Series X Digital"
                return "Console Xbox Series X"
            elif "xbox series s" in t:
                return "Console Xbox Series S"
            # ── PlayStation Consoles ──
            elif "pro" in t:
                return "Console PlayStation 5 PRO"
            elif "slim" in t:
                if "digital" in t or "edição digital" in t or "disk" not in t and "disco" not in t:
                    if "digital" in t or "edição digital" in t:
                        return "Console PlayStation 5 Slim Digital"
                return "Console PlayStation 5 Slim Standard (Disco)"
            elif "digital" in t or "edição digital" in t:
                return "Console PlayStation 5 Base Digital"
            else:
                return "Console PlayStation 5 Standard (Base/Fat)"
                
        elif category == "Controles":
            # ── PlayStation Controllers ──
            if "edge" in t and "dualsense" in t:
                return "Controle DualSense Edge (Pro)"
            elif "hori" in t or "luta" in t:
                return "Controle Fightpad Hori ALPHA"
            elif "dualsense" in t:
                return "Controle DualSense Padrão"
            # ── Xbox Controllers ──
            elif "xbox elite" in t:
                return "Controle Xbox Elite"
            elif "gamesir" in t or "g7 se" in t or "g7" in t:
                return "Controle GameSir G7 SE (Xbox)"
            elif "8bitdo" in t or "8bit" in t:
                return "Controle 8BitDo Ultimate (Xbox)"
            elif any(x in t for x in ["xbox", "x box", "xsx"]) or "controle sem fio xbox" in t:
                return "Controle Sem Fio Xbox Padrão"
            elif "controle" in t:
                return "Controle DualSense Padrão"
            else:
                return "Controle Genérico"

        elif category == "Volantes":
            if "g29" in t:
                return "Volante Logitech G29"
            elif "g920" in t:
                return "Volante Logitech G920"
            elif "g923" in t:
                if "xbox" in t:
                    return "Volante Logitech G923 (Xbox)"
                return "Volante Logitech G923"
            elif "direct drive" in t or "g pro" in t or "pro wheel" in t:
                return "Volante Logitech G PRO Direct Drive"
            elif "câmbio" in t or "shifter" in t:
                return "Câmbio Logitech Driving Force"
            else:
                return "Volante Genérico"

        elif category == "Headsets & Áudio":
            if "g pro x 2" in t:
                return "Headset Logitech G PRO X 2"
            elif "g435" in t:
                return "Headset Logitech G435"
            else:
                return "Headset/Fones Diversos"

        elif category == "Acessórios & Hardware":
            # ── Xbox Accessories ──
            if "seagate" in t and ("expansion" in t or "expansão" in t):
                return "SSD Seagate Expansion Xbox"
            elif "wd_black" in t or "wd black" in t:
                return "SSD WD_Black Expansion Xbox"
            elif ("estação de carregamento" in t or "base de carregamento" in t or "carregador" in t or "dock" in t) and "xbox" in t:
                return "Base de Carregamento Xbox"
            elif "bateria" in t and "xbox" in t:
                return "Bateria Recarregável Xbox"
            elif "cabo de força" in t and ("xbox" in t or "x box" in t):
                return "Cabo de Força Xbox"
            # ── PlayStation Accessories ──
            elif "portal" in t:
                return "PlayStation Portal"
            elif "vr2" in t:
                return "PlayStation VR2"
            elif "unidade de disco" in t or "drive" in t.replace("direct drive", ""):
                return "Leitor de Disco Avulso PS5"
            elif "base de carregamento" in t or "carregador" in t:
                return "Base de Carregamento DualSense"
            elif "cabo" in t or "cable" in t:
                return "Cabo HDMI / USB"
            elif "ssd" in t or "firecuda" in t:
                return "SSD Interno M.2"
            elif "suporte" in t:
                return "Suporte Vertical Console"
            elif "bateria" in t:
                return "Bateria Recarregável Xbox"
            else:
                return "Acessório Genérico"
                
        elif category == "Jogos":
            # Jogos não têm variação de hardware, mas podemos agrupar jogos iguais
            if "spider-man" in t:
                return "Jogo: Marvel's Spider-Man 2"
            elif "gran turismo" in t:
                return "Jogo: Gran Turismo 7"
            elif "ghost of" in t:
                return "Jogo: Ghost of Tsushima/Yōtei"
            elif "resident evil" in t:
                return "Jogo: Resident Evil"
            elif "pragmata" in t:
                return "Jogo: Pragmata"
            elif "mega man" in t:
                return "Jogo: Mega Man Collection"
            elif "ea sports" in t or "fc" in t:
                return "Jogo: EA Sports FC"
            elif "call of duty" in t:
                return "Jogo: Call of Duty (Xbox)"
            elif "forza" in t:
                return "Jogo: Forza (Xbox)"
            elif "halo" in t:
                return "Jogo: Halo (Xbox)"
            else:
                return "Jogo Genérico"
                
        return f"Outros: {title[:30]}"

    @staticmethod
    def parse_price(price_text: str) -> float:
        """
        Trata e converte a string BRL (ex: 'R$ 4.199,90') para float '4199.90'.
        """
        if not price_text or "sem" in price_text.lower() or "erro" in price_text.lower():
            return 0.0
        
        clean = re.sub(r'[^\d.,]', '', price_text)
        if not clean:
            return 0.0
            
        clean = clean.replace('.', '')
        clean = clean.replace(',', '.')
        
        try:
            return float(clean)
        except ValueError:
            return 0.0
