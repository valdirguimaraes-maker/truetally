"""Build /pt/ and /es/ pages from the English index.html.

Run from the repo root:  python3 tools/build_i18n.py
Every English string below must exist in index.html (the script stops if one is missing).
"""
import os, re, sys

T = [  # (english, portuguese-BR, spanish)
("<title>TrueTally Analytics | Reconciled Reports, Dashboards & Data Automation</title>",
 "<title>TrueTally Analytics | Relatórios conciliados, dashboards e automação de dados</title>",
 "<title>TrueTally Analytics | Reportes conciliados, dashboards y automatización de datos</title>"),
('content="Month-end finance reports, Power BI dashboards and data automation for small businesses on QuickBooks Online, Xero, Shopify and Excel. Every number is checked back to the source. Fixed scope, fully async."',
 'content="Relatórios de fechamento mensal, dashboards em Power BI e automação de dados para pequenas empresas que usam QuickBooks Online, Xero, Shopify e Excel. Cada número é conferido com a origem. Escopo fechado e atendimento 100% assíncrono."',
 'content="Reportes de cierre mensual, dashboards en Power BI y automatización de datos para pequeñas empresas que usan QuickBooks Online, Xero, Shopify y Excel. Cada número se verifica contra la fuente. Alcance cerrado y trabajo 100% asíncrono."'),
('content="TrueTally Analytics | Numbers that tie out."', 'content="TrueTally Analytics | Números confiáveis."', 'content="TrueTally Analytics | Números que cuadran."'),
('content="Reconciled reports, dashboards and data automation for small businesses. Fixed scope, fully async."',
 'content="Relatórios conciliados, dashboards e automação de dados para pequenas empresas. Escopo fechado e atendimento assíncrono."',
 'content="Reportes conciliados, dashboards y automatización de datos para pequeñas empresas. Alcance cerrado y trabajo asíncrono."'),
('aria-label="TrueTally Analytics home"', 'aria-label="TrueTally Analytics, página inicial"', 'aria-label="TrueTally Analytics, inicio"'),
('<nav aria-label="Main">', '<nav aria-label="Menu principal">', '<nav aria-label="Menú principal">'),
(">Skip to content<", ">Pular para o conteúdo<", ">Saltar al contenido<"),
(">Services</a></li>\n        <li><a href=\"#portfolio\">Portfolio</a></li>\n        <li><a href=\"#how\">How it works</a></li>\n        <li><a href=\"#about\">About</a>",
 ">Serviços</a></li>\n        <li><a href=\"#portfolio\">Portfólio</a></li>\n        <li><a href=\"#how\">Como funciona</a></li>\n        <li><a href=\"#about\">Sobre</a>",
 ">Servicios</a></li>\n        <li><a href=\"#portfolio\">Portafolio</a></li>\n        <li><a href=\"#how\">Cómo funciona</a></li>\n        <li><a href=\"#about\">Nosotros</a>"),
('btn-sm">Free scope review<', 'btn-sm">Avaliação grátis<', 'btn-sm">Evaluación gratis<'),
(">Data &amp; automation for small businesses<", ">Dados e automação para pequenas empresas<", ">Datos y automatización para pequeñas empresas<"),
('<h1>Reports and dashboards with <span class="grad">numbers that tie out.</span></h1>',
 '<h1>Relatórios e dashboards com <span class="grad">números confiáveis.</span></h1>',
 '<h1>Reportes y dashboards con <span class="grad">números que cuadran.</span></h1>'),
("We turn your QuickBooks Online, Xero, Shopify and Excel exports into reconciled month-end reports, Power BI dashboards and automations. Every number is checked back to the source, and every project has a fixed scope.",
 "Transformamos as exportações do seu QuickBooks Online, Xero, Shopify e Excel em relatórios de fechamento mensal conciliados, dashboards em Power BI e automações. Cada número é conferido com a origem, e todo projeto tem escopo fechado.",
 "Convertimos las exportaciones de su QuickBooks Online, Xero, Shopify y Excel en reportes de cierre mensual conciliados, dashboards en Power BI y automatizaciones. Cada número se verifica contra la fuente y cada proyecto tiene un alcance cerrado."),
(">Get a free scope review<", ">Solicite uma avaliação gratuita<", ">Solicite una evaluación gratuita<"),
(">See sample work<", ">Ver exemplos<", ">Ver ejemplos<"),
("<li>No calls needed</li>\n        <li>Fixed written quote</li>\n        <li>Your data stays private</li>",
 "<li>Sem ligações nem reuniões</li>\n        <li>Orçamento fechado por escrito</li>\n        <li>Seus dados ficam protegidos</li>",
 "<li>Sin llamadas ni reuniones</li>\n        <li>Cotización cerrada por escrito</li>\n        <li>Sus datos quedan protegidos</li>"),
("<strong>Month-end finance pack</strong><span>Sample · fictional company</span>",
 "<strong>Pacote de fechamento mensal</strong><span>Exemplo · empresa fictícia</span>",
 "<strong>Paquete de cierre mensual</strong><span>Ejemplo · empresa ficticia</span>"),
('alt="Sample month-end finance dashboard with profit and loss, receivables and close checks"',
 'alt="Exemplo de dashboard de fechamento mensal com DRE, contas a receber e conferências de fechamento"',
 'alt="Ejemplo de dashboard de cierre mensual con estado de resultados, cuentas por cobrar y controles de cierre"'),
("<strong>Bank vs. ledger</strong><em class=\"ok-t\">Tied out</em>", "<strong>Banco x razão</strong><em class=\"ok-t\">Conciliado</em>", "<strong>Banco vs. libro mayor</strong><em class=\"ok-t\">Conciliado</em>"),
("<strong>Shopify payouts</strong><em class=\"warn-t\">2 items to review</em>", "<strong>Repasses da Shopify</strong><em class=\"warn-t\">2 itens para revisar</em>", "<strong>Pagos de Shopify</strong><em class=\"warn-t\">2 partidas por revisar</em>"),
('aria-label="Systems we work with"', 'aria-label="Sistemas com que trabalhamos"', 'aria-label="Sistemas con los que trabajamos"'),
(">Works with your data from<", ">Trabalhamos com dados de<", ">Trabajamos con datos de<"),
('<p class="eyebrow">Services</p>\n      <h2>Clean, reconciled data your business can act on</h2>',
 '<p class="eyebrow">Serviços</p>\n      <h2>Dados organizados e conciliados para sua empresa decidir melhor</h2>',
 '<p class="eyebrow">Servicios</p>\n      <h2>Datos ordenados y conciliados para que su empresa decida mejor</h2>'),
("<h3>Month-end finance reports</h3>", "<h3>Relatórios de fechamento mensal</h3>", "<h3>Reportes de cierre mensual</h3>"),
("QuickBooks Online, Xero or Shopify exports turned into a reconciled month-end pack: P&amp;L, AR aging, cash and payout checks that refresh in one click.",
 "Transformamos as exportações do QuickBooks Online, Xero ou Shopify em um pacote de fechamento conciliado: DRE, contas a receber por vencimento, caixa e conferência de repasses, tudo atualizado com um clique.",
 "Convertimos las exportaciones de QuickBooks Online, Xero o Shopify en un paquete de cierre conciliado: estado de resultados, antigüedad de cuentas por cobrar, caja y control de pagos, todo actualizado con un clic."),
("<li>Reconciliation workbook</li><li>Power BI or Excel dashboard</li><li>List of items that don't match</li>",
 "<li>Planilha de conciliação</li><li>Dashboard em Power BI ou Excel</li><li>Lista dos itens que não batem</li>",
 "<li>Planilla de conciliación en Excel</li><li>Dashboard en Power BI o Excel</li><li>Lista de partidas que no cuadran</li>"),
("<strong>Starting at $150</strong><span>Monthly retainer from $300</span>", "<strong>A partir de US$ 150</strong><span>Plano mensal a partir de US$ 300</span>", "<strong>Desde US$ 150</strong><span>Mensualidad desde US$ 300</span>"),
("<h3>Inventory &amp; logistics analytics</h3>", "<h3>Análise de estoque e logística</h3>", "<h3>Análisis de inventario y logística</h3>"),
("See what's in stock, what's late and what to reorder. Built by a former Supply Chain &amp; Logistics Manager, in Excel and Power BI.",
 "Saiba o que há em estoque, o que está atrasado e o que precisa ser reposto. Feito por um ex-gerente de Suprimentos e Logística, em Excel e Power BI.",
 "Sepa qué hay en inventario, qué está atrasado y qué debe reponer. Creado por un ex gerente de Abastecimiento y Logística, en Excel y Power BI."),
("<li>Stock and reorder workbook</li><li>Optional Power BI dashboard</li><li>Data-quality exception list</li>",
 "<li>Planilha de estoque e reposição</li><li>Dashboard opcional em Power BI</li><li>Lista de exceções de qualidade dos dados</li>",
 "<li>Planilla de inventario y reposición</li><li>Dashboard opcional en Power BI</li><li>Lista de excepciones de calidad de datos</li>"),
("<strong>Fixed quote</strong><span>After a free review of your files</span>", "<strong>Orçamento fechado</strong><span>Após avaliação gratuita dos seus arquivos</span>", "<strong>Cotización cerrada</strong><span>Tras una evaluación gratuita de sus archivos</span>"),
("<h3>Dashboards &amp; automation</h3>", "<h3>Dashboards e automação</h3>", "<h3>Dashboards y automatización</h3>"),
("Power BI dashboards, Excel and Google Sheets models, and n8n, Python or Apps Script automations that replace manual copy-paste.",
 "Dashboards em Power BI, modelos em Excel e Google Sheets e automações com n8n, Python ou Apps Script que eliminam o trabalho manual de copiar e colar.",
 "Dashboards en Power BI, modelos en Excel y Google Sheets, y automatizaciones con n8n, Python o Apps Script que eliminan el copiar y pegar."),
("<li>Power BI from $50</li><li>Excel and Google Sheets from $35</li><li>Data automation from $100</li>",
 "<li>Power BI a partir de US$ 50</li><li>Excel e Google Sheets a partir de US$ 35</li><li>Automação de dados a partir de US$ 100</li>",
 "<li>Power BI desde US$ 50</li><li>Excel y Google Sheets desde US$ 35</li><li>Automatización de datos desde US$ 100</li>"),
("<strong>Starting at $35</strong><span>Final price after scope review</span>", "<strong>A partir de US$ 35</strong><span>Preço final após a avaliação do projeto</span>", "<strong>Desde US$ 35</strong><span>Precio final tras evaluar el proyecto</span>"),
("Final price after a free written review of your files and scope. Not included: bookkeeping, tax work or data entry.",
 "Preço final após uma avaliação gratuita, por escrito, dos seus arquivos e do projeto. Não inclui serviços contábeis, fiscais ou digitação de dados.",
 "Precio final tras una evaluación gratuita y por escrito de sus archivos y del proyecto. No incluye servicios contables, tributarios ni captura de datos."),
('<p class="eyebrow light">How it works</p>\n          <h2>Async, fixed scope, no surprises.</h2>',
 '<p class="eyebrow light">Como funciona</p>\n          <h2>Tudo por escrito, escopo fechado e sem surpresas.</h2>',
 '<p class="eyebrow light">Cómo funciona</p>\n          <h2>Todo por escrito, alcance cerrado y sin sorpresas.</h2>'),
("50% upfront and 50% on delivery. Client files are kept confidential and deleted after the project closes.",
 "50% no início e 50% na entrega. Os arquivos dos clientes são confidenciais e apagados ao final do projeto.",
 "50% al inicio y 50% a la entrega. Los archivos de los clientes son confidenciales y se eliminan al cerrar el proyecto."),
("<h3>Send your files</h3><p>A sample export and a few lines on what you need.</p>", "<h3>Envie seus arquivos</h3><p>Um exemplo de exportação e algumas linhas sobre o que você precisa.</p>", "<h3>Envíe sus archivos</h3><p>Una exportación de ejemplo y unas líneas sobre lo que necesita.</p>"),
("<h3>Free scope review</h3><p>A written scope, timeline and fixed quote.</p>", "<h3>Avaliação gratuita</h3><p>Você recebe escopo, prazo e orçamento fechado, por escrito.</p>", "<h3>Evaluación gratuita</h3><p>Reciba el alcance, el plazo y una cotización cerrada, por escrito.</p>"),
("<h3>Build &amp; tie out</h3><p>Every number is checked back to your systems.</p>", "<h3>Desenvolvimento e conferência</h3><p>Cada número é conferido com os seus sistemas.</p>", "<h3>Desarrollo y conciliación</h3><p>Cada número se verifica contra sus sistemas.</p>"),
("<h3>Deliver &amp; refresh</h3><p>Files, dashboard and a short refresh guide.</p>", "<h3>Entrega e atualização</h3><p>Arquivos, dashboard e um guia curto de atualização.</p>", "<h3>Entrega y actualización</h3><p>Archivos, dashboard y una guía breve de actualización.</p>"),
('<p class="eyebrow">Portfolio</p>\n        <h2>Sample work</h2>', '<p class="eyebrow">Portfólio</p>\n        <h2>Exemplos de projetos</h2>', '<p class="eyebrow">Portafolio</p>\n        <h2>Ejemplos de proyectos</h2>'),
("All samples use fictional companies and synthetic data. Client work is confidential and never published.",
 "Todos os exemplos usam empresas fictícias e dados sintéticos. Trabalhos de clientes são confidenciais e nunca são publicados.",
 "Todos los ejemplos usan empresas ficticias y datos sintéticos. El trabajo de clientes es confidencial y nunca se publica."),
("Fictional company · synthetic data", "Empresa fictícia · dados sintéticos", "Empresa ficticia · datos sintéticos"),
("Xero · Power BI · Finance", "Xero · Power BI · Finanças", "Xero · Power BI · Finanzas"),
("n8n · Shopify · Automation", "n8n · Shopify · Automação", "n8n · Shopify · Automatización"),
("QuickBooks · Power BI · Inventory", "QuickBooks · Power BI · Estoque", "QuickBooks · Power BI · Inventario"),
("Power BI · DAX · Logistics", "Power BI · DAX · Logística", "Power BI · DAX · Logística"),
("Power BI · Retail", "Power BI · Varejo", "Power BI · Retail"),
("<h3>Xero month-end finance pack</h3>", "<h3>Pacote de fechamento mensal no Xero</h3>", "<h3>Paquete de cierre mensual en Xero</h3>"),
("Who to chase this week, whether cash covers next month's bills, and whether the month is ready to close. Eight tie-outs, including the bank reconciliation, must pass at $0.00. Estimates are labeled. 9 automated tests.",
 "Quem cobrar nesta semana, se o caixa cobre as contas do próximo mês e se o mês está pronto para fechar. Oito conferências, incluindo a conciliação bancária, precisam fechar em US$ 0,00. As estimativas estão identificadas. 9 testes automáticos.",
 "A quién cobrar esta semana, si la caja cubre las cuentas del próximo mes y si el mes está listo para cerrar. Ocho conciliaciones, incluida la bancaria, deben cuadrar en US$ 0.00. Las estimaciones están identificadas. 9 pruebas automáticas."),
("<h3>Bank reconciliation for Xero &amp; QuickBooks</h3>", "<h3>Conciliação bancária para Xero e QuickBooks</h3>", "<h3>Conciliación bancaria para Xero y QuickBooks</h3>"),
("Bank statement vs. Xero or QuickBooks Online export. Ties to $0.00 and lists what to post: a returned customer check, fees, interest and a keying error that overstate book cash by $1,903. 6 automated tests.",
 "Extrato bancário x exportação do Xero ou QuickBooks Online. Fecha em US$ 0,00 e lista o que lançar: um cheque devolvido de cliente, tarifas, juros e um erro de digitação que inflam o caixa contábil em US$ 1.903. 6 testes automáticos.",
 "Estado de cuenta bancario vs. exportación de Xero o QuickBooks Online. Cuadra en US$ 0.00 y lista lo que se debe registrar: un cheque devuelto de un cliente, comisiones, intereses y un error de captura que inflan la caja contable en US$ 1,903. 6 pruebas automáticas."),
("<h3>Shopify payout reconciliation in n8n</h3>", "<h3>Conciliação de repasses da Shopify no n8n</h3>", "<h3>Conciliación de pagos de Shopify en n8n</h3>"),
("A daily n8n workflow ties Shopify payouts to orders and sends one alert a client can act on: $2,047.65 still owed on 2 days, with the inquiry to open. Matches an independent Python check to the cent. 7 automated tests.",
 "Um fluxo diário no n8n confere os repasses da Shopify com os pedidos e envia um único alerta com a ação a tomar: US$ 2.047,65 ainda pendentes em 2 dias, indicando a solicitação que deve ser aberta. Bate centavo a centavo com uma conferência independente em Python. 7 testes automáticos.",
 "Un flujo diario en n8n concilia los pagos de Shopify con los pedidos y envía una sola alerta con la acción a seguir: US$ 2,047.65 aún pendientes en 2 días, indicando la solicitud que se debe abrir. Cuadra al centavo con una verificación independiente en Python. 7 pruebas automáticas."),
("<h3>Inventory &amp; logistics from QuickBooks Online</h3>", "<h3>Estoque e logística a partir do QuickBooks Online</h3>", "<h3>Inventario y logística desde QuickBooks Online</h3>"),
("What to reorder today, where cash is sitting, why orders are late and which suppliers put stock at risk. Every chart ends with the action to take, and every report ties out to QuickBooks. 14 automated tests.",
 "O que repor hoje, onde o dinheiro está parado, por que os pedidos atrasam e quais fornecedores colocam o estoque em risco. Cada gráfico termina com a ação a tomar, e cada relatório bate com o QuickBooks. 14 testes automáticos.",
 "Qué reponer hoy, dónde está detenido el dinero, por qué se atrasan los pedidos y qué proveedores ponen el inventario en riesgo. Cada gráfico termina con la acción a tomar y cada reporte cuadra con QuickBooks. 14 pruebas automáticas."),
("<h3>Supply chain control tower</h3>", "<h3>Torre de controle da cadeia de suprimentos</h3>", "<h3>Torre de control de la cadena de suministro</h3>"),
("Where on-time, in-full delivery is lost (4,186 orders short vs. 3,202 late), why deliveries are late, and which distribution center needs space before the peak. Demo targets and estimates are labeled. 4 automated tests.",
 "Onde se perde a entrega completa e no prazo (4.186 pedidos incompletos x 3.202 atrasados), por que as entregas atrasam e qual centro de distribuição precisa de espaço antes do pico. As metas de demonstração e as estimativas estão identificadas. 4 testes automáticos.",
 "Dónde se pierde la entrega completa y a tiempo (4,186 pedidos incompletos vs. 3,202 atrasados), por qué se atrasan las entregas y qué centro de distribución necesita espacio antes del pico. Las metas de demostración y las estimaciones están identificadas. 4 pruebas automáticas."),
("<h3>Multi-store sales reconciliation</h3>", "<h3>Conciliação de vendas de várias lojas</h3>", "<h3>Conciliación de ventas de varias tiendas</h3>"),
("Four store exports in different formats reconciled to bank deposits. The net variance (+$441.38) hides $521.38 to resolve on 2 store-days, and the report says what to do about each one. 17 automated tests.",
 "Exportações de quatro lojas em formatos diferentes conciliadas com os depósitos bancários. A diferença líquida (+US$ 441,38) esconde US$ 521,38 a resolver em 2 dias de venda, e o relatório indica o que fazer em cada caso. 17 testes automáticos.",
 "Exportaciones de cuatro tiendas en formatos distintos conciliadas con los depósitos bancarios. La diferencia neta (+US$ 441.38) oculta US$ 521.38 por resolver en 2 días de venta, y el reporte indica qué hacer en cada caso. 17 pruebas automáticas."),
("<h3>Retail margin</h3>", "<h3>Margem no varejo</h3>", "<h3>Margen en retail</h3>"),
("Where margin leaks: deep discounts (15%+ earn 34.8% gross margin vs. 40.2%), 29 products below a 30% demo threshold, and categories that sell more than they earn. 9 reconciliation checks pass.",
 "Onde a margem escapa: descontos altos (15%+ rendem 34,8% de margem bruta x 40,2%), 29 produtos abaixo de um limite de 30% (valor de demonstração) e categorias que vendem mais do que lucram. 9 conferências aprovadas.",
 "Dónde se pierde margen: descuentos altos (15%+ dejan 34.8% de margen bruto vs. 40.2%), 29 productos bajo un umbral de 30% (valor de demostración) y categorías que venden más de lo que ganan. 9 conciliaciones aprobadas."),
("<h3>Maintenance tracker in Google Sheets</h3>", "<h3>Controle de manutenção no Google Sheets</h3>", "<h3>Control de mantenimiento en Google Sheets</h3>"),
("Each refresh shows what to clear first (e.g. 23 overdue, 10 life-safety), overdue rate by site and technician vs. a demo target, one-click service logging and a daily email via Apps Script. 14 automated tests.",
 "Cada atualização mostra o que resolver primeiro (ex.: 23 vencidas, 10 de segurança), a taxa de atraso por unidade e por técnico comparada a uma meta de demonstração, registro de serviço com um clique e um e-mail diário via Apps Script. 14 testes automáticos.",
 "Cada actualización muestra qué atender primero (p. ej., 23 vencidas, 10 de seguridad), la tasa de atraso por sede y por técnico frente a una meta de demostración, registro de servicio con un clic y un correo diario con Apps Script. 14 pruebas automáticas."),
("<h3>Excel tracker to MySQL database</h3>", "<h3>Planilha Excel para banco de dados MySQL</h3>", "<h3>De planilla Excel a base de datos MySQL</h3>"),
("A messy workbook cleaned in Python and loaded to a MySQL star schema: 13 double entries removed and 3 rows sent back with the exact cell to fix. 6 of 6 reconciliation checks pass, and totals match to the cent.",
 "Uma planilha desorganizada, tratada em Python e carregada em um modelo estrela no MySQL: 13 lançamentos duplicados removidos e 3 linhas devolvidas indicando a célula exata a corrigir. 6 de 6 conferências aprovadas, com totais que batem centavo a centavo.",
 "Una planilla desordenada, depurada en Python y cargada en un modelo estrella en MySQL: 13 registros duplicados eliminados y 3 filas devueltas con la celda exacta a corregir. 6 de 6 conciliaciones aprobadas y los totales cuadran al centavo."),
('alt="Xero month-end finance pack, sample dashboard"', 'alt="Pacote de fechamento mensal no Xero, dashboard de exemplo"', 'alt="Paquete de cierre mensual en Xero, dashboard de ejemplo"'),
('alt="Bank reconciliation for Xero and QuickBooks, sample report"', 'alt="Conciliação bancária para Xero e QuickBooks, relatório de exemplo"', 'alt="Conciliación bancaria para Xero y QuickBooks, reporte de ejemplo"'),
('alt="Shopify payout reconciliation workflow in n8n"', 'alt="Fluxo de conciliação de repasses da Shopify no n8n"', 'alt="Flujo de conciliación de pagos de Shopify en n8n"'),
('alt="Inventory and logistics dashboard from QuickBooks Online data"', 'alt="Dashboard de estoque e logística com dados do QuickBooks Online"', 'alt="Dashboard de inventario y logística con datos de QuickBooks Online"'),
('alt="Supply chain control tower dashboard"', 'alt="Dashboard de torre de controle da cadeia de suprimentos"', 'alt="Dashboard de torre de control de la cadena de suministro"'),
('alt="Multi-store sales reconciliation report"', 'alt="Relatório de conciliação de vendas de várias lojas"', 'alt="Reporte de conciliación de ventas de varias tiendas"'),
('alt="Retail margin dashboard"', 'alt="Dashboard de margem no varejo"', 'alt="Dashboard de margen en retail"'),
('alt="Maintenance tracker in Google Sheets"', 'alt="Controle de manutenção no Google Sheets"', 'alt="Control de mantenimiento en Google Sheets"'),
('alt="Excel tracker migrated to a MySQL database"', 'alt="Planilha Excel migrada para banco de dados MySQL"', 'alt="Planilla Excel migrada a una base de datos MySQL"'),
('<p class="eyebrow">About</p>\n      <h2>Dashboards and KPIs that help you decide what to do next</h2>',
 '<p class="eyebrow">Sobre</p>\n      <h2>Dashboards e KPIs que ajudam você a decidir o próximo passo</h2>',
 '<p class="eyebrow">Nosotros</p>\n      <h2>Dashboards y KPIs que le ayudan a decidir el siguiente paso</h2>'),
("I'm Valdir Guimaraes, founder of TrueTally Analytics. I design dashboards, KPI reports and data analyses that show owners and managers what is happening in their business, what changed and where to act.",
 "Sou Valdir Guimaraes, fundador da TrueTally Analytics. Crio dashboards, relatórios de KPIs e análises de dados que mostram a empresários e gestores o que está acontecendo no negócio, o que mudou e onde agir.",
 "Soy Valdir Guimaraes, fundador de TrueTally Analytics. Diseño dashboards, reportes de KPIs y análisis de datos que muestran a dueños y gerentes qué está pasando en su empresa, qué cambió y dónde actuar."),
("My background is in corporate reporting: I built the executive KPI reports that senior managers and directors relied on, pulling data from enterprise systems with SQL and turning it into clear Excel, VBA and Power BI dashboards, charts and analyses.",
 "Minha experiência vem da área de relatórios corporativos: criei os relatórios executivos de KPIs usados por gerentes e diretores, extraindo dados dos sistemas da empresa com SQL e transformando-os em dashboards, gráficos e análises claras em Excel, VBA e Power BI.",
 "Mi experiencia viene de los reportes corporativos: creé los reportes ejecutivos de KPIs que usaban gerentes y directores, extrayendo datos de los sistemas de la empresa con SQL y convirtiéndolos en dashboards, gráficos y análisis claros en Excel, VBA y Power BI."),
("In the U.S., I have helped small and mid-size companies organize their data and turn it into reports, KPI tracking and practical action plans.",
 "Nos Estados Unidos, ajudo pequenas e médias empresas a organizar seus dados e transformá-los em relatórios, acompanhamento de KPIs e planos de ação práticos.",
 "En Estados Unidos, ayudo a pequeñas y medianas empresas a organizar sus datos y convertirlos en reportes, seguimiento de KPIs y planes de acción prácticos."),
("Every chart I deliver answers a business question, and every number is checked back to the source before it reaches you.",
 "Cada gráfico que entrego responde a uma pergunta do negócio, e cada número é conferido com a origem antes de chegar até você.",
 "Cada gráfico que entrego responde una pregunta del negocio y cada número se verifica contra la fuente antes de llegar a usted."),
("<li>KPI design &amp; executive reporting</li>", "<li>Desenho de KPIs e relatórios executivos</li>", "<li>Diseño de KPIs y reportes ejecutivos</li>"),
("<li>Bachelor's, Systems Analysis &amp; Development</li>", "<li>Graduação em Análise e Desenvolvimento de Sistemas</li>", "<li>Licenciatura en Análisis y Desarrollo de Sistemas</li>"),
("<li>English · Portuguese · Spanish</li>", "<li>Português · Inglês · Espanhol</li>", "<li>Español · Inglés · Portugués</li>"),
('<p class="eyebrow light">Free scope review</p>\n        <h2>Tell us what needs to tie out.</h2>',
 '<p class="eyebrow light">Avaliação gratuita</p>\n        <h2>Conte para nós quais números precisam ser conferidos.</h2>',
 '<p class="eyebrow light">Evaluación gratuita</p>\n        <h2>Cuéntenos qué números necesita cuadrar.</h2>'),
("Describe your systems and the report you need. You'll get a written reply with questions or a fixed quote. No calls needed.",
 "Descreva seus sistemas e o relatório de que precisa. Você recebe uma resposta por escrito, com perguntas ou um orçamento fechado. Sem ligações nem reuniões.",
 "Describa sus sistemas y el reporte que necesita. Recibirá una respuesta por escrito, con preguntas o una cotización cerrada. Sin llamadas ni reuniones."),
("<p>Email: <a", "<p>E-mail: <a", "<p>Correo: <a"),
("<h3>Request your free scope review</h3>", "<h3>Solicite sua avaliação gratuita</h3>", "<h3>Solicite su evaluación gratuita</h3>"),
('data-ok="Thank you! Your message was sent. You\'ll get a written reply soon." data-err="Sorry, something went wrong. Please email contact@truetallyanalytics.com."',
 'data-ok="Obrigado! Sua mensagem foi enviada. Você receberá uma resposta por escrito em breve." data-err="Desculpe, algo deu errado. Escreva para contact@truetallyanalytics.com."',
 'data-ok="¡Gracias! Su mensaje fue enviado. Recibirá una respuesta por escrito pronto." data-err="Lo sentimos, algo salió mal. Escriba a contact@truetallyanalytics.com."'),
('value="New scope review request - truetallyanalytics.com (EN)"', 'value="Novo pedido de avaliação - truetallyanalytics.com (PT)"', 'value="Nueva solicitud de evaluación - truetallyanalytics.com (ES)"'),
('value="TrueTally Analytics website"', 'value="Site TrueTally Analytics"', 'value="Sitio TrueTally Analytics"'),
('<label>Name<input', '<label>Nome<input', '<label>Nombre<input'),
('<label>Work email<input', '<label>E-mail profissional<input', '<label>Correo de trabajo<input'),
('<label>Company<input', '<label>Empresa<input', '<label>Empresa<input'),
('<label>Main system<select', '<label>Sistema principal<select', '<label>Sistema principal<select'),
('<option>Other</option>', '<option>Outro</option>', '<option>Otro</option>'),
('<label>What do you need?<textarea', '<label>Do que você precisa?<textarea', '<label>¿Qué necesita?<textarea'),
('placeholder="The report or dashboard you need, the questions it should answer, and your deadline."', 'placeholder="O relatório ou dashboard de que precisa, as perguntas que ele deve responder e o seu prazo."', 'placeholder="El reporte o dashboard que necesita, las preguntas que debe responder y su fecha límite."'),
('>Send my request<', '>Enviar pedido<', '>Enviar solicitud<'),
("You can attach sample files after we reply. Please don't send passwords or sensitive personal data. See our <a href=\"privacy.html\">Privacy Policy</a>.",
 "Você poderá enviar arquivos de exemplo depois da nossa resposta. Não envie senhas nem dados pessoais sensíveis. Veja nossa <a href=\"privacy.html\">Política de Privacidade</a>.",
 "Podrá enviar archivos de ejemplo después de nuestra respuesta. No envíe contraseñas ni datos personales sensibles. Consulte nuestra <a href=\"privacy.html\">Política de Privacidad</a>."),
("<span>Numbers that tie out.</span>", "<span>Números confiáveis.</span>", "<span>Números que cuadran.</span>"),
('<li><a href="#services">Services</a></li>\n      <li><a href="#portfolio">Portfolio</a></li>\n      <li><a href="privacy.html">Privacy</a></li>',
 '<li><a href="#services">Serviços</a></li>\n      <li><a href="#portfolio">Portfólio</a></li>\n      <li><a href="privacy.html">Privacidade</a></li>',
 '<li><a href="#services">Servicios</a></li>\n      <li><a href="#portfolio">Portafolio</a></li>\n      <li><a href="privacy.html">Privacidad</a></li>'),
("© 2026 TrueTally Analytics. All rights reserved.", "© 2026 TrueTally Analytics. Todos os direitos reservados.", "© 2026 TrueTally Analytics. Todos los derechos reservados."),
]

LANGS = {"pt": ("pt-BR", 1), "es": ("es", 2)}

def switcher(cur, prefix):
    items = [("en", "EN", "English", prefix or "./"), ("pt", "PT", "Português", prefix + "pt/"), ("es", "ES", "Español", prefix + "es/")]
    out = []
    for code, label, name, href in items:
        cur_attr = ' aria-current="page"' if code == cur else ""
        out.append(f'<a href="{href}" hreflang="{"pt-BR" if code=="pt" else code}" lang="{"pt-BR" if code=="pt" else code}" title="{name}"{cur_attr}>{label}</a>')
    return '<div class="lang" role="navigation" aria-label="Language">' + "".join(out) + "</div>"

HREFLANG = ('<link rel="alternate" hreflang="en" href="https://truetallyanalytics.com/">\n'
            '<link rel="alternate" hreflang="pt-BR" href="https://truetallyanalytics.com/pt/">\n'
            '<link rel="alternate" hreflang="es" href="https://truetallyanalytics.com/es/">\n'
            '<link rel="alternate" hreflang="x-default" href="https://truetallyanalytics.com/">')

CTA_MARK = '<a href="#contact" class="btn btn-primary btn-sm">'

LD = {
 "en": ("en", "en_US", "Reconciled month-end reports, Power BI dashboards and data automation for small businesses on QuickBooks Online, Xero, Shopify and Excel."),
 "pt": ("pt-BR", "pt_BR", "Relatórios de fechamento mensal conciliados, dashboards em Power BI e automação de dados para pequenas empresas."),
 "es": ("es", "es_419", "Reportes de cierre mensual conciliados, dashboards en Power BI y automatización de datos para pequeñas empresas."),
}

def jsonld(cur, canonical):
    import json
    lang, _, desc = LD[cur]
    data = {"@context": "https://schema.org", "@graph": [
      {"@type": "ProfessionalService", "@id": "https://truetallyanalytics.com/#business", "name": "TrueTally Analytics",
       "url": canonical, "logo": "https://truetallyanalytics.com/brand/TrueTally_Symbol.svg", "image": "https://truetallyanalytics.com/og-image.png",
       "email": "contact@truetallyanalytics.com", "description": desc, "inLanguage": lang, "priceRange": "$$",
       "areaServed": ["United States", "Latin America", "Brazil"],
       "knowsAbout": ["Power BI", "Data reconciliation", "QuickBooks Online", "Xero", "Shopify", "Excel", "SQL", "Python", "KPI dashboards", "Data automation"],
       "founder": {"@type": "Person", "name": "Valdir Guimaraes", "jobTitle": "Founder & Data Analytics Consultant"}},
      {"@type": "WebSite", "@id": "https://truetallyanalytics.com/#website", "url": "https://truetallyanalytics.com/", "name": "TrueTally Analytics", "inLanguage": ["en", "pt-BR", "es"]}]}
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + '</script>'

def add_common(html, cur, prefix, canonical):
    html = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', html, flags=re.S)
    html = re.sub(r'<meta property="og:locale"[^>]*>\n?', '', html)
    html = html.replace('<meta property="og:type"', '<meta property="og:locale" content="' + LD[cur][1] + '">\n<meta property="og:type"', 1)
    html = html.replace('</head>', jsonld(cur, canonical) + '\n</head>', 1)
    html = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{canonical}">\n' + HREFLANG, html, count=1)
    html = re.sub(r'<div class="lang".*?</div>', '', html, flags=re.S)
    html = re.sub(r'<div class="nav-right">(.*?)</div>\s*</div>\s*</header>', lambda m: m.group(1) + "\n  </div>\n</header>", html, count=1, flags=re.S)
    html = re.sub(r'(<a href="#contact" class="btn btn-primary btn-sm">[^<]*</a>)', lambda m: '<div class="nav-right">' + switcher(cur, prefix) + m.group(1) + "</div>", html, count=1)
    return html

def main():
    src = open("index.html", encoding="utf-8").read()
    src = re.sub(r'\n<link rel="alternate"[^>]*>', '', src)
    missing = [t[0][:70] for t in T if t[0] not in src]
    if missing:
        sys.exit("Missing English strings:\n" + "\n".join(missing))
    open("index.html", "w", encoding="utf-8").write(add_common(src, "en", "", "https://truetallyanalytics.com/"))
    for code, (lang, col) in LANGS.items():
        h = src
        for row in T:
            h = h.replace(row[0], row[col])
        h = h.replace('<html lang="en">', f'<html lang="{lang}">')
        h = re.sub(r'(src|href)="((?:brand|img)/[^"]+|styles\.css(?:\?v=[^"]*)?|favicon-32\.png|apple-touch-icon\.png)"', r'\1="../\2"', h)
        h = h.replace('content="https://truetallyanalytics.com/"', f'content="https://truetallyanalytics.com/{code}/"')
        h = add_common(h, code, "../", f"https://truetallyanalytics.com/{code}/")
        os.makedirs(code, exist_ok=True)
        open(f"{code}/index.html", "w", encoding="utf-8").write(h)
    print("built: index.html, pt/index.html, es/index.html")

if __name__ == "__main__":
    main()
