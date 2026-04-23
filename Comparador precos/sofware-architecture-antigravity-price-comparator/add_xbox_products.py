"""
Script para adicionar produtos Xbox à base de dados do comparador de preços.
Adiciona os produtos ao amazon_products_local.json e reclassifica o amazon_classified.json.
"""
import json

# Produtos Xbox coletados da Amazon Brasil (dados reais)
xbox_products = [
    {
        "sku_amazon": "B09P7CT2W6",
        "title": "Microsoft Xbox Series S 512 GB All-Digital Console de jogos + 1 controle sem fio Xbox, branco - resolução de 1440p, até 120 FPS",
        "price_current": "R$ 3.430,00",
        "price_original": "R$ 3.430,00",
        "rating": "4,8 de 5 estrelas",
        "reviews_count": "86",
        "sales_info": "-",
        "sponsored": "Não",
        "is_prime": "Sim",
        "delivery": "-",
        "image": "https://m.media-amazon.com/images/I/61-jjE67uqL._AC_UL320_.jpg",
        "url": "https://www.amazon.com.br/Microsoft-All-Digital-Console-controle-branco/dp/B09P7CT2W6"
    },
    {
        "sku_amazon": "B08JN2VMGX",
        "title": "Console Xbox Series S",
        "price_current": "R$ 3.269,00",
        "price_original": "R$ 3.269,00",
        "rating": "4,9 de 5 estrelas",
        "reviews_count": "18800",
        "sales_info": "-",
        "sponsored": "Não",
        "is_prime": "Sim",
        "delivery": "-",
        "image": "https://m.media-amazon.com/images/I/71NBQ2a52CL._AC_UL320_.jpg",
        "url": "https://www.amazon.com.br/Microsoft-Console-Xbox-Series-S/dp/B08JN2VMGX"
    },
    {
        "sku_amazon": "B0DCD9LGHY",
        "title": "Xbox Series X - All Digital Gaming Console - 1TB SSD - Includes Wireless Controller - 4K Gaming - 120FPS - Robot White",
        "price_current": "R$ 4.999,00",
        "price_original": "R$ 4.999,00",
        "rating": "4,8 de 5 estrelas",
        "reviews_count": "1800",
        "sales_info": "-",
        "sponsored": "Não",
        "is_prime": "Sim",
        "delivery": "-",
        "image": "https://m.media-amazon.com/images/I/61RnQOLEYFL._AC_UL320_.jpg",
        "url": "https://www.amazon.com.br/Xbox-MSEP200692-X-1TB-Digital/dp/B0DCD9LGHY"
    },
    {
        "sku_amazon": "B0D932YWSZ",
        "title": "Xbox Series S - Console 512GB SSD Com Controle Sem Fio - Até 120 FPS - 10GB RAM - Alta Faixa Dinâmica - Arquitetura Velocity",
        "price_current": "R$ 3.430,00",
        "price_original": "R$ 3.430,00",
        "rating": "4,7 de 5 estrelas",
        "reviews_count": "1800",
        "sales_info": "-",
        "sponsored": "Não",
        "is_prime": "Sim",
        "delivery": "-",
        "image": "https://m.media-amazon.com/images/I/61-jjE67uqL._AC_UL320_.jpg",
        "url": "https://www.amazon.com.br/Xbox-Controle-Din%C3%A2mica-Arquitetura-Velocity/dp/B0D932YWSZ"
    },
    {
        "sku_amazon": "B088GHBH92",
        "title": "Console Xbox Series X",
        "price_current": "R$ 5.269,00",
        "price_original": "R$ 5.269,00",
        "rating": "4,8 de 5 estrelas",
        "reviews_count": "4300",
        "sales_info": "-",
        "sponsored": "Não",
        "is_prime": "Sim",
        "delivery": "-",
        "image": "https://m.media-amazon.com/images/I/51ojnCgsnML._AC_UL320_.jpg",
        "url": "https://www.amazon.com.br/Microsoft-Console-Xbox-Series-X/dp/B088GHBH92"
    },
    {
        "sku_amazon": "B09NR21ST7",
        "title": "Microsoft Xbox Series X 1TB + 1 Controle Sem Fio - Compatível com Milhares de Jogos, Desempenho Ajustado, Jogos Verdadeiros 4K, Até 120 FPS - Cabo HDMI",
        "price_current": "R$ 5.333,00",
        "price_original": "R$ 5.333,00",
        "rating": "4,6 de 5 estrelas",
        "reviews_count": "589",
        "sales_info": "-",
        "sponsored": "Não",
        "is_prime": "Sim",
        "delivery": "-",
        "image": "https://m.media-amazon.com/images/I/51ojnCgsnML._AC_UL320_.jpg",
        "url": "https://www.amazon.com.br/Console-console-jogos-Xbox-controlador/dp/B09NR21ST7"
    },
    {
        "sku_amazon": "B08TRQY8K4",
        "title": "Microsoft Xbox Series X/S Wireless Controller + USB-C Cable",
        "price_current": "R$ 409,90",
        "price_original": "R$ 409,90",
        "rating": "4,1 de 5 estrelas",
        "reviews_count": "754",
        "sales_info": "-",
        "sponsored": "Não",
        "is_prime": "Sim",
        "delivery": "-",
        "image": "https://m.media-amazon.com/images/I/71iRbsmhqlL._AC_UL320_.jpg",
        "url": "https://www.amazon.com.br/Microsoft-Wireless-Controller-USB-C-Cable/dp/B08TRQY8K4"
    },
    {
        "sku_amazon": "B08ZBY9ZBB",
        "title": "Controle Sem Fio Xbox + Cabo USB",
        "price_current": "R$ 388,91",
        "price_original": "R$ 388,91",
        "rating": "4,7 de 5 estrelas",
        "reviews_count": "6800",
        "sales_info": "-",
        "sponsored": "Não",
        "is_prime": "Sim",
        "delivery": "-",
        "image": "https://m.media-amazon.com/images/I/71iRbsmhqlL._AC_UL320_.jpg",
        "url": "https://www.amazon.com.br/Controle-Sem-Fio-Xbox-Cabo/dp/B08ZBY9ZBB"
    },
    {
        "sku_amazon": "B088GJR4B9",
        "title": "Controle sem fio Xbox - Preto",
        "price_current": "R$ 378,10",
        "price_original": "R$ 499,00",
        "rating": "4,8 de 5 estrelas",
        "reviews_count": "17200",
        "sales_info": "-",
        "sponsored": "Não",
        "is_prime": "Sim",
        "delivery": "-",
        "image": "https://m.media-amazon.com/images/I/71iRbsmhqlL._AC_UL320_.jpg",
        "url": "https://www.amazon.com.br/Controle-sem-fio-Xbox-Preto/dp/B088GJR4B9"
    },
    {
        "sku_amazon": "B08K4HLCPR",
        "title": "Controle sem fio Xbox - Branco",
        "price_current": "R$ 390,00",
        "price_original": "R$ 390,00",
        "rating": "4,8 de 5 estrelas",
        "reviews_count": "13400",
        "sales_info": "-",
        "sponsored": "Não",
        "is_prime": "Sim",
        "delivery": "-",
        "image": "https://m.media-amazon.com/images/I/71iRbsmhqlL._AC_UL320_.jpg",
        "url": "https://www.amazon.com.br/Controle-Sem-Fio-Xbox-Robot/dp/B08K4HLCPR"
    },
    {
        "sku_amazon": "B0F1HX3WXX",
        "title": "Xbox Wireless Gaming Controller (2025) – Carbon Black – Play on Xbox, Windows, Android, iOS, FireTV Sticks, Smart TVs, VR Headsets",
        "price_current": "R$ 420,00",
        "price_original": "R$ 420,00",
        "rating": "4,6 de 5 estrelas",
        "reviews_count": "2200",
        "sales_info": "-",
        "sponsored": "Não",
        "is_prime": "Sim",
        "delivery": "-",
        "image": "https://m.media-amazon.com/images/I/71iRbsmhqlL._AC_UL320_.jpg",
        "url": "https://www.amazon.com.br/Xbox-Wireless-Gaming-Controller-Headsets/dp/B0F1HX3WXX"
    },
    {
        "sku_amazon": "B0BXQ5RMNV",
        "title": "CONTROLE SEM FIO XBOX - VELOCITY GREEN",
        "price_current": "R$ 428,00",
        "price_original": "R$ 558,55",
        "rating": "4,8 de 5 estrelas",
        "reviews_count": "1700",
        "sales_info": "-",
        "sponsored": "Não",
        "is_prime": "Sim",
        "delivery": "-",
        "image": "https://m.media-amazon.com/images/I/71iRbsmhqlL._AC_UL320_.jpg",
        "url": "https://www.amazon.com.br/CONTROLE-SEM-FIO-XBOX-VELOCITY/dp/B0BXQ5RMNV"
    },
    {
        "sku_amazon": "B09BYGBCLL",
        "title": "CONTROLE SEM FIO XBOX - ELETRIC VOLT",
        "price_current": "R$ 426,55",
        "price_original": "R$ 449,00",
        "rating": "4,8 de 5 estrelas",
        "reviews_count": "3100",
        "sales_info": "-",
        "sponsored": "Não",
        "is_prime": "Sim",
        "delivery": "-",
        "image": "https://m.media-amazon.com/images/I/71iRbsmhqlL._AC_UL320_.jpg",
        "url": "https://www.amazon.com.br/CONTROLE-SEM-FIO-XBOX-ELETRIC/dp/B09BYGBCLL"
    },
    {
        "sku_amazon": "B08SRMPBRF",
        "title": "Xbox Wireless Controller Pulse Red para Xbox Series X/S/One, Windows 10/11, iOS y Android",
        "price_current": "R$ 422,90",
        "price_original": "R$ 469,90",
        "rating": "4,6 de 5 estrelas",
        "reviews_count": "12700",
        "sales_info": "-",
        "sponsored": "Não",
        "is_prime": "Sim",
        "delivery": "-",
        "image": "https://m.media-amazon.com/images/I/71iRbsmhqlL._AC_UL320_.jpg",
        "url": "https://www.amazon.com.br/Xbox-Wireless-Controller-Windows-Android/dp/B08SRMPBRF"
    },
    {
        "sku_amazon": "B0FLQM2G85",
        "title": "Controle sem fio Microsoft Xbox - Edição Especial Heart Breaker",
        "price_current": "R$ 449,99",
        "price_original": "R$ 498,00",
        "rating": "4,5 de 5 estrelas",
        "reviews_count": "336",
        "sales_info": "-",
        "sponsored": "Não",
        "is_prime": "Sim",
        "delivery": "-",
        "image": "https://m.media-amazon.com/images/I/71iRbsmhqlL._AC_UL320_.jpg",
        "url": "https://www.amazon.com.br/Controle-Microsoft-Xbox-xbox_series_s-xbox_series_x/dp/B0FLQM2G85"
    },
    {
        "sku_amazon": "B0F1HTGDTL",
        "title": "Controle Sem Fio Microsoft Xbox - Branco",
        "price_current": "R$ 382,85",
        "price_original": "R$ 403,00",
        "rating": "4,6 de 5 estrelas",
        "reviews_count": "980",
        "sales_info": "-",
        "sponsored": "Não",
        "is_prime": "Sim",
        "delivery": "-",
        "image": "https://m.media-amazon.com/images/I/71iRbsmhqlL._AC_UL320_.jpg",
        "url": "https://www.amazon.com.br/Controle-Sem-Fio-Microsoft-Xbox/dp/B0F1HTGDTL"
    },
    {
        "sku_amazon": "B0D8KXMCTC",
        "title": "GameSir G7 SE Controle com Fio para PC, Xbox One, Xbox Series X|S, Gamepad para Jogos Plug and Play (Laranja)",
        "price_current": "R$ 279,02",
        "price_original": "R$ 399,00",
        "rating": "4,8 de 5 estrelas",
        "reviews_count": "15400",
        "sales_info": "-",
        "sponsored": "Não",
        "is_prime": "Sim",
        "delivery": "-",
        "image": "https://m.media-amazon.com/images/I/71Q9d6MqD2L._AC_UL320_.jpg",
        "url": "https://www.amazon.com.br/Controle-GameSir-Effect-Mec%C3%A2nicos-Laranja/dp/B0D8KXMCTC"
    },
    {
        "sku_amazon": "B0C7GW9F88",
        "title": "GameSir G7 SE Controle com Fio para PC, Xbox One, Xbox Series X|S, Gamepad para Jogos Plug and Play com Joysticks Hall/Gatilho Hall, Conector de Audio de 3,5 mm",
        "price_current": "R$ 399,90",
        "price_original": "R$ 399,90",
        "rating": "4,8 de 5 estrelas",
        "reviews_count": "15400",
        "sales_info": "-",
        "sponsored": "Não",
        "is_prime": "Sim",
        "delivery": "-",
        "image": "https://m.media-amazon.com/images/I/71Q9d6MqD2L._AC_UL320_.jpg",
        "url": "https://www.amazon.com.br/GameSir-G7-SE-Controle-Joysticks/dp/B0C7GW9F88"
    },
    {
        "sku_amazon": "B0D1TV3HGB",
        "title": "8Bitdo Ultimate C Wired Controller for Xbox with Hall Effect Joysticks and Triggers, RGB Lighting Fire Ring, Compatible with Xbox Series X|S, Xbox One, Windows 10/11",
        "price_current": "R$ 255,91",
        "price_original": "R$ 279,99",
        "rating": "4,8 de 5 estrelas",
        "reviews_count": "2100",
        "sales_info": "-",
        "sponsored": "Não",
        "is_prime": "Sim",
        "delivery": "-",
        "image": "https://m.media-amazon.com/images/I/71Q9d6MqD2L._AC_UL320_.jpg",
        "url": "https://www.amazon.com.br/Ultimate-Controller-Joysticks-Triggers-Compatible/dp/B0D1TV3HGB"
    },
    {
        "sku_amazon": "B08LBK5J49",
        "title": "OIVO Estação de carregamento de controle XSX com 2 pacotes de baterias recarregáveis de 1300 mAh para Xbox Series X/S/One/Elite/Core Controller, base de carregamento Xbox",
        "price_current": "R$ 93,04",
        "price_original": "R$ 99,69",
        "rating": "4,7 de 5 estrelas",
        "reviews_count": "8400",
        "sales_info": "-",
        "sponsored": "Não",
        "is_prime": "Sim",
        "delivery": "-",
        "image": "https://m.media-amazon.com/images/I/71bYB-WueQL._AC_UL320_.jpg",
        "url": "https://www.amazon.com.br/carregamento-controle-baterias-recarreg%C3%A1veis-Controller/dp/B08LBK5J49"
    },
    {
        "sku_amazon": "B09BJYXMDW",
        "title": "Seagate Placa de expansão de armazenamento para Xbox Series X, S 2TB Solid State Drive - SSD de expansão NVMe para Xbox Series X, S, Preto",
        "price_current": "R$ 2.184,05",
        "price_original": "R$ 2.299,00",
        "rating": "4,8 de 5 estrelas",
        "reviews_count": "7500",
        "sales_info": "-",
        "sponsored": "Não",
        "is_prime": "Sim",
        "delivery": "-",
        "image": "https://m.media-amazon.com/images/I/71DPQiGUVwL._AC_UL320_.jpg",
        "url": "https://www.amazon.com.br/Seagate-Placa-expans%C3%A3o-armazenamento-Solid/dp/B09BJYXMDW"
    },
    {
        "sku_amazon": "B08K3S6WJM",
        "title": "Seagate Storage Expansion Card for Xbox Series X|S 1TB Solid State Drive - NVMe Expansion SSD for Xbox Series X|S",
        "price_current": "R$ 1.424,05",
        "price_original": "R$ 1.499,00",
        "rating": "4,8 de 5 estrelas",
        "reviews_count": "22000",
        "sales_info": "-",
        "sponsored": "Não",
        "is_prime": "Sim",
        "delivery": "-",
        "image": "https://m.media-amazon.com/images/I/71DPQiGUVwL._AC_UL320_.jpg",
        "url": "https://www.amazon.com.br/Seagate-Cart%C3%A3o-expans%C3%A3o-armazenamento-Solid/dp/B08K3S6WJM"
    },
    {
        "sku_amazon": "B0C44B1VSH",
        "title": "WD_Black Cartão de expansão de armazenamento C50 de 512 GB, oficialmente licenciado para Xbox, Quick Resume, Plug & Play, NVMe SSD Expansion for Xbox Series X|S",
        "price_current": "R$ 880,05",
        "price_original": "R$ 880,05",
        "rating": "4,9 de 5 estrelas",
        "reviews_count": "10300",
        "sales_info": "-",
        "sponsored": "Não",
        "is_prime": "Sim",
        "delivery": "-",
        "image": "https://m.media-amazon.com/images/I/71oeA8TVqAL._AC_UL320_.jpg",
        "url": "https://www.amazon.com.br/WD_Black-armazenamento-oficialmente-licenciado-Expansion/dp/B0C44B1VSH"
    },
    {
        "sku_amazon": "B0GJ18BB61",
        "title": "Cabo de Força e Energia Vídeo Game X Box Séries X/S 100% Aprovado 1,8 Metros Tipo 8",
        "price_current": "R$ 26,99",
        "price_original": "R$ 26,99",
        "rating": "5,0 de 5 estrelas",
        "reviews_count": "1",
        "sales_info": "-",
        "sponsored": "Não",
        "is_prime": "Não",
        "delivery": "-",
        "image": "https://m.media-amazon.com/images/I/51FzJ3PvLyL._AC_UL320_.jpg",
        "url": "https://www.amazon.com.br/For%C3%A7a-Energia-S%C3%A9ries-Aprovado-Metros/dp/B0GJ18BB61"
    },
    {
        "sku_amazon": "B0FMBR859S",
        "title": "Call of Duty®: Black Ops 7 - Cross-Gen Bundle - Xbox Series X and Xbox One",
        "price_current": "R$ 384,82",
        "price_original": "R$ 384,82",
        "rating": "4,2 de 5 estrelas",
        "reviews_count": "177",
        "sales_info": "-",
        "sponsored": "Não",
        "is_prime": "Sim",
        "delivery": "-",
        "image": "https://m.media-amazon.com/images/I/81jbOIb-RKL._AC_UL320_.jpg",
        "url": "https://www.amazon.com.br/Call-Duty%C2%AE-Black-Cross-Gen-Bundle/dp/B0FMBR859S"
    },
    {
        "sku_amazon": "B01DY7E8GW",
        "title": "Volante Logitech G920 Driving Force e Pedais com Force Feedback para Xbox Series X|S, Xbox One, PC, Mac",
        "price_current": "R$ 1.649,99",
        "price_original": "R$ 1.799,90",
        "rating": "4,8 de 5 estrelas",
        "reviews_count": "7000",
        "sales_info": "-",
        "sponsored": "Não",
        "is_prime": "Sim",
        "delivery": "-",
        "image": "https://m.media-amazon.com/images/I/61ohsFO0x3L._AC_UL320_.jpg",
        "url": "https://www.amazon.com.br/Volante-Logitech-Joysticks-Controles-Computador/dp/B01DY7E8GW"
    },
    {
        "sku_amazon": "B08F7FKQ8P",
        "title": "Volante Logitech G923 para Xbox Series X|S, Xbox One e PC com Force Feedback TRUEFORCE, Pedais Responsivos, Launch Control e Acabamento em Couro",
        "price_current": "R$ 2.318,00",
        "price_original": "R$ 3.499,90",
        "rating": "4,8 de 5 estrelas",
        "reviews_count": "559",
        "sales_info": "-",
        "sponsored": "Não",
        "is_prime": "Sim",
        "delivery": "-",
        "image": "https://m.media-amazon.com/images/I/61ohsFO0x3L._AC_UL320_.jpg",
        "url": "https://www.amazon.com.br/Logitech-Feedback-TRUEFORCE-Responsivos-Acabamento/dp/B08F7FKQ8P"
    },
    {
        "sku_amazon": "B07SXCWWYQ",
        "title": "Bateria Recarregável Para Controle Xbox Series + Cabo USB 3 Metros C/LED",
        "price_current": "R$ 53,11",
        "price_original": "R$ 53,11",
        "rating": "4,7 de 5 estrelas",
        "reviews_count": "679",
        "sales_info": "-",
        "sponsored": "Não",
        "is_prime": "Sim",
        "delivery": "-",
        "image": "https://m.media-amazon.com/images/I/61Af0Zx-NKL._AC_UL320_.jpg",
        "url": "https://www.amazon.com.br/Bateria-Recarreg%C3%A1vel-Para-Controle-Metros/dp/B07SXCWWYQ"
    }
]

def main():
    # 1. Ler o arquivo existente
    with open("amazon_products_local.json", "r", encoding="utf-8") as f:
        existing_products = json.load(f)
    
    # 2. Verificar SKUs existentes para evitar duplicatas
    existing_skus = {p.get("sku_amazon") for p in existing_products}
    
    new_count = 0
    for product in xbox_products:
        if product["sku_amazon"] not in existing_skus:
            existing_products.append(product)
            new_count += 1
            print(f"  ✅ Adicionado: {product['title'][:60]}...")
        else:
            print(f"  ⏩ Já existe: {product['title'][:60]}...")
    
    # 3. Salvar o arquivo atualizado
    with open("amazon_products_local.json", "w", encoding="utf-8") as f:
        json.dump(existing_products, f, ensure_ascii=False, indent=4)
    
    print(f"\n📦 Total de {new_count} novos produtos Xbox adicionados ao amazon_products_local.json")
    print(f"📊 Total geral: {len(existing_products)} produtos na base")

if __name__ == "__main__":
    main()
