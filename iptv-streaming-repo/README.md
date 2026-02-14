# Repositório de Streaming IPTV Completo

Este repositório contém uma solução base para gerenciamento e distribuição de listas IPTV, incluindo um backend em Python para servir listas M3U dinâmicas e scripts de utilidade.

## Estrutura do Projeto

| Diretório | Descrição |
| :--- | :--- |
| **backend/** | Servidor Flask que gerencia os canais e gera a lista M3U. |
| **frontend/** | Interface web para visualização e administração (em desenvolvimento). |
| **scripts/** | Ferramentas para validação de links e processamento de dados. |
| **docs/** | Documentação técnica e guias de usuário. |

## Como Executar o Backend

1. Navegue até a pasta `backend`.
2. Instale as dependências: `pip install flask requests`.
3. Execute o servidor: `python app.py`.
4. Acesse a lista M3U em: `http://localhost:5000/api/m3u`.

## Guia para Smart TV Toshiba

Para utilizar este serviço na sua Smart TV Toshiba, siga as recomendações abaixo baseadas no seu sistema operacional:

### Sistema VIDAA
O sistema VIDAA é o mais comum nas TVs Toshiba modernas. Recomendamos os seguintes aplicativos:
- **Duplex IPTV**: Alta estabilidade e interface intuitiva.
- **Smart IPTV**: Muito popular, permite carregar a lista via site oficial.
- **SS IPTV**: Opção gratuita disponível na loja de aplicativos.

### Sistema Fire TV Edition
Se a sua Toshiba utiliza o sistema da Amazon:
- **IPTV Smarters Pro**: O aplicativo mais completo.
- **TiviMate**: Melhor experiência visual similar à TV por assinatura.

---
*Nota: Este projeto é para fins educacionais e de organização de conteúdo próprio.*
