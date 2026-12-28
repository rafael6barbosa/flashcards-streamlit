# Flashcards

Aplicativo de estudos feito com Streamlit. Permite organizar flashcards e questões em coleções e decks, acompanhar revisões e praticar meditação Tratak.

## Funcionalidades

- Estudo de flashcards com frente, verso, tags e registro de acertos, erros e tempo de revisão.
- Estudo de questões de múltipla escolha (alternativas A-D).
- Indicadores de desempenho por deck.
- Cadastro e exclusão de coleções, decks, cards e questões.
- Importação em lote de cards e questões por CSV ou JSON.
- Temporizador e histórico de sessões de meditação Tratak.
- Login por e-mail e senha, com redefinição de senha por link enviado por e-mail.

## Requisitos

- Python 3.10 ou superior.
- PostgreSQL acessivel pela aplicacao.
- Uma conta SMTP com envio autenticado por STARTTLS para habilitar a recuperação de senha.

## Instalacao e inicializacao

No Windows, execute `setup.bat` para criar o ambiente virtual e instalar as dependências. Depois, inicie o aplicativo com `run.bat`.

Também é possível iniciar manualmente:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m streamlit run src\app.py
```

Na primeira inicialização, o aplicativo cria as tabelas necessárias no banco configurado.

## Configuracao

Defina as variáveis abaixo em um arquivo `.env` na raiz do projeto ou nos Secrets do Streamlit. Os arquivos `.env` e `.streamlit/secrets.toml` são ignorados pelo Git. Nunca publique credenciais reais no repositório.

```dotenv
DATABASE_URL=postgresql://usuario:senha@localhost:5432/flashcards
ADMIN_EMAIL=admin@exemplo.com
ADMIN_PASSWORD=troque-esta-senha

SMTP_HOST=smtp.exemplo.com
SMTP_PORT=587
SMTP_USERNAME=usuario-smtp
SMTP_PASSWORD=senha-smtp
SMTP_FROM_EMAIL=flashcards@exemplo.com
APP_URL=http://localhost:8501
```

`DATABASE_URL` é obrigatória. `ADMIN_EMAIL` e `ADMIN_PASSWORD` são opcionais; quando definidos juntos, a conta é criada na inicialização se ainda não existir. A senha de administrador deve ser definida por um mecanismo seguro fora do código.

As configurações SMTP são necessárias para o envio de links de recuperação. A porta 465 usa SSL e as portas STARTTLS usam `starttls()`. `SMTP_USERNAME` e `SMTP_PASSWORD` devem ser fornecidos juntos; se o servidor não exigir autenticação, ambos podem ser omitidos. Em produção, `APP_URL` deve ser a URL pública completa da aplicação, sem barra final nem parâmetros de consulta. O valor local padrão é `http://localhost:8501`.

Para Zoho Mail, use o servidor correspondente à região da conta:

```dotenv
SMTP_HOST=smtp.zoho.com
SMTP_PORT=465
SMTP_USERNAME=usuario@seudominio.com
SMTP_PASSWORD=senha-de-aplicativo-zoho
SMTP_FROM_EMAIL=usuario@seudominio.com
APP_URL=https://seu-app.streamlit.app
```

Para uma organização gratuita Zoho, use `smtp.zoho.com`. Para uma organização paga, use `smtppro.zoho.com`. As duas opções usam porta 465 com SSL. Para contas Zoho europeias, use `smtp.zoho.eu`. Configure a autenticação multifator e gere uma senha de aplicativo no Zoho antes de preencher `SMTP_PASSWORD`; não use a senha normal da conta.

No Streamlit Community Cloud, cadastre os mesmos valores em **App settings > Secrets**, em formato TOML, por exemplo:

```toml
DATABASE_URL = "postgresql://usuario:senha@host:5432/flashcards"
ADMIN_EMAIL = "admin@exemplo.com"
ADMIN_PASSWORD = "troque-esta-senha"
SMTP_HOST = "smtp.exemplo.com"
SMTP_PORT = "587"
SMTP_USERNAME = "usuario-smtp"
SMTP_PASSWORD = "senha-smtp"
SMTP_FROM_EMAIL = "flashcards@exemplo.com"
APP_URL = "https://seu-app.streamlit.app"
```

## Recuperação de senha

Na página de login, abra **Esqueceu sua senha?** e informe o e-mail. A tela sempre apresenta uma resposta genérica, sem confirmar se a conta existe. Se o endereço estiver cadastrado e o SMTP estiver funcionando, será enviado um link válido por 30 minutos.

O link abre um formulário para definir e confirmar uma senha com pelo menos oito caracteres. O token é aleatório, armazenado no banco somente como hash, inválido após o primeiro uso e substituído quando uma nova solicitação é criada para a mesma conta. Links expirados ou já utilizados não alteram a senha; solicite outro link.

Falhas de configuração ou envio SMTP não são exibidas na página para preservar essa resposta genérica. Os detalhes ficam no log do processo Streamlit. Verifique a configuração SMTP e os logs se a mensagem não chegar.

## Importação de dados

### Cards

O CSV deve ter as colunas `front` e `back`; `tags` é opcional. O JSON deve ser uma lista de objetos no formato:

```json
[
  {"front": "Pergunta", "back": "Resposta", "tags": "tema, revisao"}
]
```

### Questões

CSV e JSON aceitam `pergunta`, `opcao_a`, `opcao_b`, `opcao_c`, `opcao_d` e `resposta` (A, B, C ou D). Também é aceito o campo `opcoes` como objeto JSON com as chaves `A`, `B`, `C` e `D`.

## Estrutura

```text
src/
  app.py                 Interface Streamlit e fluxo de autenticação
  db.py                  Schema e operações PostgreSQL
  solidos_platonicos.py  SVGs usados na tela de meditação
requirements.txt         Dependencias Python
setup.bat                Criação do ambiente e instalação no Windows
run.bat                  Inicialização no Windows
tests/
  test_password_reset.py Testes do fluxo de redefinição
```

## Desenvolvimento

As dependências estão listadas em `requirements.txt`. Execute os testes com:

```powershell
python -m unittest discover -s tests -v
```

Para validar a sintaxe dos módulos principais:

```powershell
python -m py_compile src\app.py src\db.py
```
