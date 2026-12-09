# agent-projects-tools

`agent-projects-tools` — единое хранилище переносимых правил, скилов и reference-материалов для AI-агентов, используемых в разных проектах.

Текущий целевой агент: Codex.

## Назначение

Репозиторий хранит проектно-независимые материалы для AI-агентов:

1. bootstrap-инструкции агента;
2. переносимые правила поведения и работы;
3. переиспользуемые skill-пакеты;
4. шаблон проектного профиля;
5. reference-материалы и reusable skill assets для повторяемых workflow.

Материалы можно копировать, подключать или адаптировать в других проектах без привязки к исходному коду конкретного приложения.

## Состав репозитория

Основные элементы:

```text
.
├── AGENTS.md
├── LICENSE
├── README.md
├── .codex/
│   ├── project.template.md
│   ├── agents/
│   │   └── <agent-name>.toml
│   └── rules/
└── .agents/
    └── skills/
        └── <skill-name>/
            ├── SKILL.md
            ├── agents/
            │   └── openai.yaml
            ├── references/
            └── scripts/
```

Назначение элементов:

- `AGENTS.md` — короткий bootstrap-файл. Он безусловно применяет `.codex/rules/request_routing.md`, использует `CODEX_PROJECT.md` в целевых проектах и передаёт подробную проверку зависимостей правилу `.codex/rules/material_dependencies.md`.
- `.codex/project.template.md` — шаблон для создания `CODEX_PROJECT.md` в корне целевого проекта. Это не активное правило.
- `.codex/rules/` — переносимые правила Codex. Шаблон проектного профиля в эту директорию не входит.
- `.codex/agents/` — переносимые TOML-конфигурации специализированных субагентов Codex, не являющиеся rules или skills.
- `.agents/skills/` — переиспользуемые skill-пакеты.
- `SKILL.md` — обязательная точка входа skill-пакета с routing description, областью применения, workflow и явными hard dependencies, когда они существуют.
- `agents/openai.yaml` — необязательная metadata для интерфейса и default prompt.
- `references/` — необязательные подробные примеры, checklists, официальные источники и специализированные workflow.
- `scripts/` — необязательные reusable executable assets skill-пакета. Если такой asset нужен target-проекту во время build/runtime, проект использует собственную явно управляемую копию или эквивалент, а не исполняет файл напрямую из `.agents/skills/`.
- `LICENSE` — лицензия MIT.

`CODEX_PROJECT.md` намеренно не хранится в этом репозитории: он создаётся отдельно в каждом целевом проекте и содержит только применимые для него profiles, rules, skills, команды и политики. При работе над самим `agent-projects-tools` действует template repository mode: rules, skills и project template рассматриваются как поддерживаемые исходные материалы, а `CODEX_PROJECT.md` не создаётся.

## Универсальная прединициализация целевого проекта (только при подключении материалов)

Этот раздел предназначен **для агента, выполняющего первоначальное внедрение agent-projects-tools** в другой репозиторий. Он относится ко всем технологиям, которые поддерживаются текущим набором материалов (Go, Python, C, C#, Unity, Blender, TypeScript, Vue, C++/Qt и другие), а не только к C++/Qt. После подготовки проекта обычные агенты читают выбранные параметры из CODEX_PROJECT.md и применяют активные rules/skills; повторная инвентаризация среды на каждую задачу не требуется.

Перед копированием/активацией материалов выполните ограниченное исследование **только релевантного данному проекту** стека и среды:

1. Из исходников, manifest/lock files, CMake/прочих build configs, CI, существующих тестов и документации определите языки, стандарты, фреймворки, библиотеки, версионные ограничения и реальные задачи проекта. Отличайте используемые зависимости от случайно установленных SDK и инструментов.
2. Исследуйте доступные средства разработки и проверки в том окружении, где фактически исполняется агент: компиляторы, runtime, SDK, build/test tools, анализаторы, отладчики, поддерживаемые MCP/LSP интерфейсы. Для VS Code учитывайте настройки workspace/user, связанные расширения и локальный/удалённый extension host (SSH/WSL/container) только в той мере, в какой к ним имеется реальный read-only доступ. Например, code --list-extensions --show-versions показывает установки доступного extension host, но не доказывает, какой language server активен и видит ли Codex панель Problems/несохранённые буферы.
3. Сопоставьте IDE-конфигурацию с рабочим build context: активные компилятор и preset/target, defines/includes, CMake generator, Qt SDK или иной фреймворк, диагностика и тестовая среда. Для C и C++ учитывайте cpptools против clangd, clang-tidy с применимыми к языку checks, compilation database и ограничения выбранного генератора (в том числе Visual Studio для CMake); Clazy и Qt SDK относятся только к Qt-профилям; не считайте инструменты взаимозаменяемыми по названию. Для остальных стеков применяйте аналогичное сопоставление их реальных runtime/IDE/CI средств (например, gopls для Go).
4. Используйте лишь разрешённые read-only проверки. Даже команда с названием configure, test, debug или lint может писать кеши, загружать пакеты, запускать процессы и менять окружение: анализируйте эффекты до запуска. Не устанавливайте расширения, компиляторы, MCP, SDK и зависимости, не меняйте IDE, генератор, глобальные настройки или исходники без отдельной авторизации.
5. Выберите минимально достаточные профили, rules/skills и их **полное замыкание hard dependencies** на основании подтверждённого стека. Не активируйте профиль просто потому, что инструмент обнаружен. Перенесите обязательные материалы, проверяя точные имена и собственные ограничения activation.
6. Заполните CODEX_PROJECT.md из .codex/project.template.md **итоговыми** версиями, путями/источниками конфигурации, активными профилями, доступными интерфейсами, проверочными командами и политиками. Не переносите в итоговый профиль процедуру предварительного поиска. Отсутствие доступа к IDE/LSP, неподтверждённые версии или несовместимость описывайте явно как неизвестные/недоступные, а не придумывайте успешную проверку.
7. Проверьте согласованность профиля с репозиторием, SDK, CI, scope команд, активацией зависимостей и текущими разрешениями. При материальной неоднозначности не назначайте произвольную технологию по умолчанию и не устанавливайте программы самостоятельно.

Эта процедура прединициализации не вводит нового режима полномочий: запрос пользователя и .codex/rules/request_routing.md по-прежнему ограничивают все изменения. Инструкции обнаружения должны оставаться в **README**, а .codex/project.template.md описывает уже выбранную рабочую конфигурацию.

## Как использовать в другом проекте

1. Скопируйте или подключите `AGENTS.md` в целевой проект.
2. Скопируйте `.codex/project.template.md` в корень целевого проекта под именем `CODEX_PROJECT.md`.
3. Всегда перенесите `.codex/rules/request_routing.md`. Это обязательное bootstrap-правило, которое нельзя удалить, отключить, заменить или установить в `none`.
4. Удалите из созданного профиля неиспользуемые опциональные разделы и оставьте только активные stack profiles, rules, skills, команды проверки, integrations и project-specific policies.
5. Если выбранный rule или skill объявляет hard dependencies, перенесите `.codex/rules/material_dependencies.md` и сами обязательные материалы. Validator применяется bootstrap-файлом независимо от `Active Rules`; отдельная запись активации для него не требуется.
6. Явно активируйте каждую обязательную зависимость через `Active Rules`, `Active Skills`, stack profile или специализированный profile section. Отсутствие validator rule или обязательного материала считается ошибкой профиля.
7. Перенесите только остальные нужные файлы из `.codex/rules/` и целиком соответствующие пакеты из `.agents/skills/`.
8. Не подключайте `.codex/project.template.md` как rule после создания проектного `CODEX_PROJECT.md`.
9. Не активируйте language-, framework-, database-, cache-, HTTP-client-, styling-, testing- или external-system-материалы без activation signal, разрешённого их entrypoint и `AGENTS.md`. Прямое упоминание технологии не является активацией, если entrypoint требует project profile.
10. Для `cashews` используйте `python_cashews_cache.md + python-cashews-cache` и специализированный Python cashews cache profile.
11. Для `python-nats-kv-cache` сохраните специализированный NATS KV cache profile: версии `nats-py` и `nats-server`, JetStream/account/domain, bucket ownership/configuration, key/codec/CAS/invalidation/outage/batch policies и exact `python_nats_kv_cache.md + python-nats-kv-cache` pair.
12. Для SQLAlchemy с MySQL через `aiomysql` активируйте `python-sqlalchemy-core + python-sqlalchemy-mysql` и объявите точные server family/version, driver/version sources, pool, timeout, isolation, SQL mode, charset/collation, migration и integration-test policies.
13. Для `jira-data-center` сохраните специализированный Jira Data Center profile: exact rule/skill pair, declared `8.22.x` или точную `8.22.z`, instance/environment и источники configuration. Runtime version проверяется через `/rest/api/2/serverInfo`; другая major/minor версия требует отдельных проверенных материалов.
14. Для параметризуемой SVG-графики во Vue активируйте `vue3-typescript-vite`, профиль `vue-svg-graphics` и exact `vue_svg_graphics.md + vue-svg-graphics-expert` pair. CSS, CSS animation, Tailwind, UI validation и testing остаются отдельными опциональными overlays.
15. Для custom/contrib nodes Node-RED используйте TypeScript-стандарт: одновременно активируйте `typescript-core`, `node-red-contrib`, exact `typescript_core.md + typescript-core` и `node_red_contrib.md + node-red-contrib-expert` pairs. Runtime source хранится в `.ts`, Node-RED загружает сгенерированный `.js`; project-owned postbuild или явно эквивалентный workflow собирает/валидирует Node-RED artifacts после компиляции, а канонический `.agents/skills/node-red-contrib-expert/scripts/node-red-postbuild.mjs` используется только как переносимый источник для проектной копии. Node-RED runtime/component tests подключаются отдельным `node-red-contrib-testing` profile, а Jest/browser/separate-process E2E остаются независимыми overlays.
16. Для TypeScript Fastify 5.x активируйте профиль `fastify` с точными парами `fastify.md + fastify-expert` и `typescript_core.md + typescript-core`. Зафиксируйте подтверждённый runtime, версии плагинов, composition, HTTP/schema/lifecycle и testing policies; JavaScript-only не поддерживается этим профилем.
17. Для Blender 5.2 используйте профильные пары `blender-core`, `blender-modeling`, `blender-materials-texturing`, `blender-rigging-animation`, `blender-mcp` и `blender-unity` только по фактической области задачи. `blender-core` является базой предметных Blender-профилей; официальный `blender-mcp` остаётся независимым automation overlay, а `blender-unity` задаёт Blender-side контракт подготовки ассетов для Unity без переноса Unity-owned importer/runtime state в Blender.

`CODEX_PROJECT.md` описывает возможности проекта, активные материалы и project-specific policy, но сам по себе не разрешает side effects. Максимальная область разрешённых действий определяется текущим сообщением пользователя через `request_routing.md`; активные rules/skills могут только сузить эту область, но не расширить её. Перед mutation каждое планируемое действие должно удовлетворять и request-routing gate, и всем применимым активным материалам.

## Специализированные субагенты Codex

В .codex/agents/ находятся десять готовых TOML-конфигураций. Для целевого проекта перенесите выбранные файлы в каталог .codex/agents/ и определите их применение в разделе Agent Roles And Model Selection файла CODEX_PROJECT.md. Наличие файла не активирует rule/skill и не разрешает выполнение действий вне запроса пользователя. Эти конфигурации отличаются от метаданных skill-пакетов .agents/skills/*/agents/openai.yaml.

| Субагент | Модель / effort | Задача |
| --- | --- | --- |
| architect_stability | gpt-6.2-sol / xhigh | Независимый проектировщик: совместимость и стабильность |
| architect_evolution | gpt-6.2-sol / xhigh | Независимый проектировщик: целостность и сопровождаемость |
| database_architect | gpt-6.2-sol / xhigh | Независимый предметный архитектор БД: целостность данных, транзакции, миграции, эксплуатация |
| code_explorer | gpt-6-luna / high | Исследование кодовой базы и реальных путей выполнения |
| docs_researcher | gpt-6-luna / high | Проверка документации и контрактов API |
| complex_implementer | gpt-6.2-sol / high | Реализация сложных изменений |
| simple_implementer | gpt-6-luna / high | Локальные исправления и шаблонный код |
| test_engineer | gpt-6.2-sol / high | Независимые позитивные и негативные проверки, воспроизведение дефектов и приёмка |
| code_reviewer | gpt-6.2-sol / high | Независимый code review |
| deep_debugger | gpt-6.2-astra / xhigh | Сложные баги и проверка архитектурных противоречий |

Для делегирования обязательно правило `.codex/rules/subagent_coordination.md`: каждое новое назначение выполняется в НОВОМ потоке без истории родителя (`spawn_agent` + `fork_turns: "none"` в MultiAgentV2). `followup_task` и повторное использование завершённого потока запрещены. По умолчанию (`in-session-only`) субагент возвращает полный итоговый отчёт координатору в сессии, без требования создавать каталог, проверять его исключение из Git или вести файловый индекс. При явном выборе `Subagent handoff persistence: local-ephemeral` и авторизованной реализации с субагентами каждый субагент **обязан самостоятельно** записать полный отчёт в выделенный уникальный неизменяемый файл `.agent-handoffs/<task_scope_id>/`, создать отсутствующие безопасные каталоги и вернуть координатору путь, идентификатор поручения, статус и существенные замечания. Куратор назначает идентификаторы и пути, проверяет отчёты до зависимых назначений, единолично ведёт актуальный `index.md` и публикует собственные решения. Перед завершением проверяет полноту и фактический режим обмена. При невозможности безопасной записи агент передаёт полный отчёт в сессии с причиной, а куратор явно сообщает о переходе на этот режим. Если отчёты записаны, но не удалось безопасно обновить индекс, куратор использует проверенные полные отчёты в сессии и отдельно сообщает об ошибке индекса, не перезаписывая файлы субагентов. Разрешение на такие отчёты входит в авторизованную делегированную реализацию при включённом режиме, включая read-only специалистов; read-only запросы пользователя по-прежнему не разрешают файловые записи. Чужие отчёты и индекс субагенты не изменяют и читают только назначенные предшествующие отчёты. Никаких дополнительных task notes, Git-коммитов или Obsidian-записей.

Необязательный контроль вызовов приведён в `.codex/hooks.example.json` и `.codex/hooks/require_fresh_subagent.py`. Файл-пример НЕ активируется автоматически: для целевого проекта замените абсолютные пути к Python/скрипту, включая `commandWindows` для Windows, явно подключите и доверьте hook в Codex. Локальные Python-тесты: `python -m unittest discover -s .codex/hooks/tests`; они не устанавливают hook и не проверяют интеграцию с конкретной сборкой Codex. Проверяйте его на используемой версии Codex: `PreToolUse` — дополнительный ограничитель, а не абсолютная защита.

Базовая политика делегирования для целевых проектов с включёнными субагентами допускает только авторизованные изменения исполняемого кода и тестов. Запросы исключительно на документацию, комментарии и инструкции не делегируются. Для архитектурных решений оба архитектора сначала формируют независимые предложения, затем получают аргументированную критику друг друга через основного агента. Итоговое решение требует явного согласия обоих; при недоказанном противоречии привлекается deep_debugger. Основной агент отвечает за финальную проверку. Read-only в TOML — ограничение поведения: реальный sandbox и разрешения наследуются от основного агента.

При выполнении проверок куратор и субагенты контролируют временные процессы и другие ресурсы, запущенные в рамках задачи: устанавливают владельца, используют профильный способ завершения и проверяют результат, когда это наблюдаемо. Общий принцип закреплён в `AGENTS.md` и `.codex/rules/subagent_coordination.md`; конкретные способы освобождения браузеров, тестовых серверов, контейнеров и пакетных процессов остаются в активных правилах и навыках соответствующего инструмента. Чужие, общие и управляемые клиентом MCP-процессы не завершаются по совпадению имени или порта.

Куратор и субагенты также проверяют **функциональные границы** изменений: запрошенное поведение и необходимые для корректности меры отличаются от необязательных улучшений. Для запрошенной функции достаточно связи с исходным требованием; для не запрошенного отдельно существенного поведения (например, полного сканирования БД при запуске, фонового восстановления или новых конфигурационных режимов), объявленного необходимым, требуется проверяемый контракт/инвариант, конкретный риск нарушения и оценка более простого достаточного решения. Одобрение архитектуры не расширяет запрос пользователя; необоснованные добавления откладываются до отдельного согласования. Проверка действует и при `Architecture Gate = NOT_REQUIRED`, а ревьюер фиксирует нарушения как `UNJUSTIFIED_SCOPE_EXPANSION`.

### Database Architect: предметная архитектура данных

`database_architect` подключается **явно** через `Selected role files` в `CODEX_PROJECT.md`. Это независимый read-only эксперт уровня Principal Database Architect, а не третий универсальный архитектор, исполнитель SQL-миграций или DBA с правом доступа к production. Его оценка охватывает модель данных, ключи и инварианты, транзакции и конкуренцию, индексы и планы, совместимость миграций/backfill, безопасность и изоляцию арендаторов, репликацию, восстановление, RPO/RTO и межсистемную согласованность. При подтверждённых требованиях к согласованности распределённого процесса архитектор сравнивает существующее решение, локальные транзакции, Saga, TCC и технически поддерживаемый 2PC/XA; надёжную публикацию и обработку сообщений (Outbox/Inbox, идемпотентность, CDC) оценивает как самостоятельные или дополняющие механизмы. Хранимые процедуры остаются одним из вариантов реализации, а не обязательной частью любого из этих паттернов. Конкретный стек/версия должны быть проверены по проекту; MySQL, SQLite, PostgreSQL, ClickHouse и MariaDB не считаются взаимозаменяемыми. Предметные SQLAlchemy skills применяются только по активной и совместимой конфигурации проекта.

Когда роль выбрана, куратор оценивает фактический риск изменений в хранилище. Для существенных изменений сохраняемого контракта/схемы, транзакционной целостности, миграции имеющихся данных, multi-tenancy/приватности, значимой производительности, репликации, резервирования или интеграционной согласованности предметное заключение **обязательно**. Для доказанно локальной низкорисковой SQL/ORM-правки его можно обоснованно не назначать. Значимое изменение **архитектуры данных** по-прежнему требует двух системных архитекторов. DBA предоставляет одинаковые проверенные ограничения обоим до их независимых предложений, а затем в новой чистой сессии проверяет **точную финальную редакцию** (`candidate_revision`).

`db_assessment_status` отделён от Architecture Gate: `NOT_REQUIRED` (есть обоснование), `PENDING`, `CLEAR`, `CHANGES_REQUIRED`, `BLOCKED`, `STALE`. При обязательной оценке до завершения зависимых изменений нужен `CLEAR`, относящийся к актуальной финальной редакции и базе данных; прежний отчёт после значимых изменений недействителен. `CLEAR` не утверждает всю архитектуру, не заменяет тестирование/ревью и не даёт третьего голоса. Оба системных архитектора независимо подтверждают один канонический дизайн; итоговый Architecture Gate переводит в APPROVED только куратор. Доказанные замечания DBA должны быть исправлены либо опровергнуты проверяемыми фактами и повторно рассмотрены, а не проигнорированы.

Оценка DBA передаётся координатору как `Database Architecture Assessment` с исходными данными, наблюдаемыми контрактами, фактами/гипотезами, альтернативами, рисками, `candidate_revision` и статусом. При разрешённом `local-ephemeral` сам DBA сохраняет полный версионированный результат в назначенный уникальный файл, например `architecture/database-assessment-a02-v1.md`; координатор проверяет и индексирует его. Это исключение только для собственного отчёта, а не для SQL, кода или конфигурации. Важное ограничение: даже `EXPLAIN ANALYZE` или SQL, называемый read-only, может выполнять реальную нагрузку; агент предлагает только безопасные способы проверки и не подключается к production самостоятельно.

### Architecture Gate и порядок выполнения

До начала зависимой работы куратор выбирает роли и устанавливает архитектурное состояние для конкретного рабочего потока. Без архитекторов — NOT_REQUIRED. При их назначении, в том числе посреди реализации, сразу действует PENDING: куратор и исполнители останавливают проектирование кода, изменения, новые тестовые сценарии и приёмку; разрешённый сбор фактов и спор двух архитекторов продолжаются.

Остановку необходимо подтвердить: запросить прерывание, дождаться подтверждения/завершения затронутых команд и проверить частичные изменения в общей рабочей области. Сообщение агенту «остановись» само по себе не гарантирует прекращения записи. До подтверждения безопасной паузы зависимая работа заблокирована.

| Architecture Gate | Значение |
| --- | --- |
| NOT_REQUIRED | Архитекторы не назначены |
| PENDING | Архитекторы назначены, общего решения нет |
| APPROVED | Оба подтвердили идентичную финальную редакцию, куратор утвердил handoff |
| REOPENED | Подтверждено, что само архитектурное решение требует пересмотра |
| BLOCKED | Архитектурные требования, доказательства или согласие недоступны |

Архитекторы независимо разрабатывают предложения, критикуют их и **оба подтверждают одну точную финальную редакцию**. Затем куратор выпускает Architecture Handoff: область задачи, версию решения, исходные требования и ревизию, неизменяемый утверждённый дизайн с двумя подтверждениями, своё утверждение, контракты, ограничения, риски и обязательные проверки. После сжатия контекста необходимо подтвердить состояние Gate: при NOT_REQUIRED — само решение куратора не назначать архитекторов; при APPROVED — актуальный Architecture Handoff и его утверждения. Если необходимое подтверждение недоступно, затронутая работа не возобновляется. Вне разрешённого локального handoff новые файлы, заметки и внешние записи автоматически не создаются.

**Ошибка реализации — не ошибка архитектуры.** Если выполнимый архитектурный контракт нарушен кодом, исправляет имплементатор, архитектура остаётся APPROVED. Если установлен дефект самого решения, затронутый поток переходит в REOPENED, оба архитектора повторно согласуют новую редакцию. При неоднозначной причине применяют read-only диагностику, а не автоматически открывают архитектуру. Статус тестов самостоятельный: APPROVED совместим с testing_status=BLOCKED при недоступной тестовой среде.

### Независимые тесты, Validation Gate и ревью

После APPROVED (или явно NOT_REQUIRED) имплементатор пишет назначенный код, а test_engineer готовит позитивные, негативные, граничные и регрессионные сценарии по исходным требованиям и актуальной архитектуре. При обнаружении ошибки тестировщик классифицирует её причину, формирует воспроизводимый отчёт и возвращает исправимую реализационную ошибку разработчику. После исправления проводит новые проверки, не ослабляя правильные ожидания. Если архитектура оказывается неверной, повторное согласование предшествует зависимым исправлениям.

Перед окончательной приёмкой куратор фиксирует **Validation Gate**: стабильный снимок исходников, тестов, фикстур и значимой конфигурации, включая незакоммиченные и новые файлы. Проверки выполняются без параллельного изменения этих входных данных (либо в отдельно разрешённом изолированном рабочем дереве). Неподтверждённая стабильность снимка не позволяет выдать ACCEPTED. Любая последующая значимая правка требует повторной проверки затронутых результатов. Создавать Git commit только ради снимка не обязательно.

Куратор заранее определяет, нужны ли независимые тестировщик и code_reviewer: на сложных и рискованных задачах оба предполагаются обязательными, а на небольших безопасных задачах отклонение объясняется явно. Обязательные проектные тесты нельзя отменить пропуском субагента. Состояния тестирования, ревью и архитектуры независимы; их не следует смешивать в одном BLOCKED.

### Потоки, параллельные сессии и обновление целевых проектов

У Codex есть ограничение на количество открытых потоков: куратор ожидает результаты или закрывает завершённые потоки; каждое новое назначение требует новой чистой сессии. Если подтверждённый режим без наследования истории недоступен, делегирование останавливается вместо запуска с унаследованным контекстом. Потоки одной сессии разделяют рабочую среду и разрешения; инструкции «read-only» не создают физическую файловую блокировку. Для нескольких параллельных сессий нужны проверенная изоляция рабочих деревьев либо согласованная политика одного пишущего процесса. Worktree не создаётся автоматически и не разрешается инструкциями субагента.

При обновлении материалов agent-projects-tools в целевом проекте синхронизируйте: `AGENTS.md`, `.codex/rules/request_routing.md`, **обязательный при включённых субагентах** `.codex/rules/subagent_coordination.md`, раздел Agent Roles And Model Selection в `CODEX_PROJECT.md` и выбранные `.codex/agents/*.toml`. При явном запросе на подключение `local-ephemeral` установите этот режим в `CODEX_PROJECT.md`, добавьте исключение корня `.agent-handoffs/` в `.gitignore` целевого проекта (предпочтительно `/.agent-handoffs/`), физически создайте безопасный корневой каталог при отсутствии и проверьте его доступность, исключение из Git и отсутствие отслеживаемых handoff-файлов. Не создавайте фиктивные задачи или отчёты. Отсутствие каталога позднее не отключает режим: субагент создаёт необходимые каталоги при разрешённой публикации. При обновлении уже подключённого проекта переносите новые правила, профиль и все выбранные TOML одновременно: старые роли запрещают запись отчётов. Перед делегированием проверяйте согласованность фактически подключённых инструкций; несовместимые роли не запускаются до устранения противоречия, а не исправляются без разрешения пользователя. Установка hook остаётся отдельной добровольной операцией. Проверьте соответствие названий ролей, моделей и текущей версии handoff. Автоматическая CI-проверка соблюдения этого контракта в целевых проектах не устанавливается вместе с шаблоном.

### Настройка главного агента и параллельности в целевом проекте

В доверенном целевом проекте можно использовать следующие настройки .codex/config.toml (пример, а не часть исходного репозитория шаблонов):

~~~toml
model = "gpt-6.2-sol"
model_reasoning_effort = "xhigh"

[agents]
enabled = true
max_concurrent_threads_per_session = 4
~~~

Значение 4 ограничивает число одновременно открытых потоков субагентов, не считая основного. Это рекомендуемое начальное значение, а не обязательное ограничение. При существующем .codex/config.toml объедините параметры с текущим конфигом, не перезаписывая остальные настройки. Параметры роли и уровня рассуждения для каждого выбранного субагента уже находятся в его TOML; отдельные объявления в [agents] не требуются. Запись в CODEX_PROJECT.md не переключает модель текущей сессии. Доступность моделей/effort зависит от версии Codex и аккаунта; недоступные комбинации следует явно диагностировать, не заменяя молча.

Документация Codex: https://learn.chatgpt.com/docs/agent-configuration/subagents, https://learn.chatgpt.com/docs/hooks и https://learn.chatgpt.com/docs/config-file/config-reference. Исходный код `fork_turns`: https://github.com/openai/codex/blob/main/codex-rs/core/src/tools/handlers/multi_agents_v2/spawn.rs.

## Фактическое покрытие

Таблица отражает реально существующие rules и skill-пакеты, а не планируемые профили.

| Область | Фактическое покрытие |
| --- | --- |
| Маршрутизация и общие правила | `request_routing.md`, `material_dependencies.md`, `subagent_coordination.md` (условная активация), `source_code_hygiene.md`, `git.md` |
| Актуальная техническая документация | `context7_documentation.md` для опционального Context7 MCP retrieval |
| Обязательная документация кода | `code_comment_quality.md` + `code-comment-quality`: документирование всех функций/методов и переменных/полей/констант в затронутом коде, полнота и человекопонятность объяснений |
| Язык code-adjacent prose | `comment-language-audit` |
| C — язык и стиль | `c_core.md` + `c-core`: стандарты, указатели, ownership, UB, арифметика, буферы, структуры данных, API/ABI и диагностика; `c_style.md` + `c-style`: идиомы и scoped formatting |
| C — конкурентность, сборка и тестирование | `c_concurrency.md` + `c-concurrency`, `c_build.md` + `c-build`, `c_testing.md` + `c-testing`: атомарность, потоки, lifecycle, toolchain, CMake/Make/Meson, sanitizers и тесты |
| C++17+ язык и стиль | `cpp_core.md` + `cpp-core`: ownership/RAII, ABI и C interop, concurrency, VS Code diagnostics, clangd/clang-tidy, debugging; `cpp_style.md` + `cpp-style`: .clang-format и безопасная область форматирования |
| C++ исходящие HTTP-клиенты | `cpp_http_client.md` + `cpp-http-client`: выбранный проектом libcurl/cpr/иной транспорт, HTTP/1.1 и HTTP/2, TLS, безопасные opt-in retries, rate limits, SSE-протокол и изолированные проверки |
| Qt 6 HTTP-клиенты | `qt_http_client.md` + `qt-http-client`: QNetworkAccessManager, QNetworkReply, Qt REST 6.7+, HTTP/2, асинхронная отмена, QTimer retries и SSE без дополнительных библиотек |
| CMake — общая сборочная инфраструктура | `cmake_core.md` + `cmake-core`: CMake language, targets, presets, toolchains, dependencies, diagnostics, CTest, install/export, CPack и CI |
| C++ сборка и тестирование | `cpp_cmake.md` + `cpp-cmake`: C++ standards, ABI, modules, mixed C/C++, Qt integration поверх CMake core; `cpp_testing.md` + `cpp-testing`: CTest, existing test frameworks, sanitizers и coverage по настройкам проекта |
| Qt 6 Core и Widgets | `qt_core.md` + `qt-core`: QObject, signals/slots, event loop, thread affinity, Clazy; `qt_widgets.md` + `qt-widgets`: GUI и model/view contracts |
| Qt 6 Testing и Quick/QML | `qt_testing.md` + `qt-testing`: QTest, QSignalSpy, GUI/event-loop tests; `qt_quick_qml.md` + `qt-quick-qml`: QML modules, bindings, qmllint/qmlls, C++ integration |
| Kotlin core | `kotlin_core.md` + `kotlin-core`: идиомы, null safety, типы, архитектура/API, Java interop, ресурсы, toolchain и диагностика |
| Kotlin Coroutines, Flow и тестирование | `kotlin_coroutines.md` + `kotlin-coroutines`, `kotlin_flow.md` + `kotlin-flow`, `kotlin_testing.md` + `kotlin-testing`: structured concurrency, Job/scope, cancellation, StateFlow/SharedFlow, backpressure, virtual time и lifecycle tests |
| Android SDK и архитектура | `android_core.md` + `android-core`: components, lifecycle, ViewModel, Hilt, Room, DataStore, state и permissions |
| Android Gradle | `android_gradle.md` + `android-gradle`: AGP, Kotlin DSL, built-in Kotlin, versions/locks/verification, variants, APK/AAB и CI |
| Android UI/UX | `android_ui_ux.md` + `android-ui-ux`: design system, Material 3/Expressive, adaptive UX, accessibility, Apple HIG adaptation |
| Android Compose и testing | `android_compose.md` + `android-compose`, `android_testing.md` + `android-testing`: Material 3, UI state, navigation/accessibility, JVM/instrumentation, ADB и device matrix |
| Android native, VPN и security | `android_ndk_jni.md` + `android-ndk-jni`, `android_vpn.md` + `android-vpn`, `android_security.md` + `android-security`: JNI, ELF/ABI/16 КБ, TUN FD, protect, routing, lifecycle, Keystore, IPC, TLS и backup |
| Сетевое программирование и Data Plane | `network_core.md + network-core`, `network_dataplane.md + network-dataplane`: IP/transport, socket/TUN, packet flow, FIB, flow lifecycle, egress protection |
| VPN и userspace networking | `ipsec_strongswan.md + ipsec-strongswan`, `lwip_expert.md + lwip-expert`, `wireguard_go.md + wireguard-go`, `gvisor_netstack.md + gvisor-netstack`: IKE/SA, PPP/L2TP, WireGuard, netstack и буферы |
| Динамическая маршрутизация, DNS и сетевые проверки | `network_bgp.md + network-bgp`, `network_dns.md + network-dns`, `network_testing.md + network-testing`: RIB/FIB, GoBGP/BART, DNS transport/cache, изолированные стенды и packet evidence |
| C# core и style | `csharp_core.md`, `csharp-core`, `csharp_style.md`, `csharp-style` для version-aware C#, `.editorconfig`-first naming/formatting и безопасных style-изменений |
| Unity 6.3 | `unity_core.md`, `unity-core`, `unity_editor.md`, `unity-editor`, `unity_testing.md`, `unity-testing` для Unity 6000.3.x runtime/Editor/test boundaries |
| Official Unity CLI | `unity_cli.md`, `unity-cli` для официального Unity CLI; priority baseline `1.0.0-beta.10`, `unity mcp`/live Editor + Pipeline command discovery, batch/CI fallback и routed side effects |
| Blender 5.2 | `blender_core.md`, `blender-core`, `blender_modeling.md`, `blender-modeling`, `blender_materials_texturing.md`, `blender-materials-texturing`, `blender_rigging_animation.md`, `blender-rigging-animation` для Blender 5.2.x data model и asset authoring |
| Official Blender Lab MCP | `blender_mcp.md`, `blender-mcp` для официального Blender Lab MCP; priority baseline `1.0.3`, live Editor first, scene/docs/screenshot inspection, bounded `bpy` execution и headless fallback |
| Blender → Unity | `blender_unity.md`, `blender-unity` для Blender 5.2.x → Unity 6000.3.x asset boundary: FBX, scale/axes, mesh/UV/normals, textures/material data, rigs/animation, blend shapes, LOD и import validation |
| Go: язык, тесты, Huma v2 | `go_core.md`, `go-core` (идиоматичный Go, API, конкурентность, жизненный цикл, модули/сборка, производительность); `go_testing.md`, `go-testing` (unit, `httptest`, race/fuzz и benchmark regression); `go_huma_v2.md`, `go-huma-v2` (типизированные HTTP API, OpenAPI 3.1) |
| Go: CGO и native ABI | `go_cgo.md` + `go-cgo`: указатели, pinning, allocator ownership, native callbacks/threads, FD/handles, ABI, runtime lifecycle, сборка и измерения; обязательные пары `go_core.md + go-core` и `c_core.md + c-core` |
| Go: observability, security, outgoing HTTP | `go_observability.md` + `go-observability` (логи, метрики, трассы); `go_security.md` + `go-security` (фиксированная проектная модель риска и security review); `go_http_client.md` + `go-http-client` (стандартный `net/http`, таймауты, retries и тестирование) — независимые опциональные профили |
| Go: локальный и NATS KV кэш | `go_local_cache.md` + `go-local-cache` (Otter v2, ограниченный по размеру in-process кэш); `go_nats_kv_cache.md` + `go-nats-kv-cache` (официальный `nats.go/jetstream`, bucket TTL, CAS, watcher, изоляция окружений) — независимые опциональные профили |
| Go: GORM и SQLite/Goose | `go_gorm.md`, `go-gorm` для backend-neutral ORM; `go_gorm_sqlite_goose.md`, `go-gorm-sqlite-goose` для SQLite-драйверов, PRAGMA, блокировок и миграций Goose v3 |
| Python core и тестирование | `python-core`, `python-testing`, `python-service-e2e-testing` |
| Python backend | `python-fastapi-expert`, `python-cashews-cache`, `python-sqlalchemy-core`, `python-sqlalchemy-sqlite`, `python-sqlalchemy-mysql`, `python-httpx-client`, `python-backend-security` |
| Python distributed cache | `python_nats_kv_cache.md`, `python-nats-kv-cache` для NATS JetStream Key/Value |
| TypeScript и Node.js | `typescript-core`, `typescript-jest-testing`, `eslint-typescript`, `prettier-formatting`, `nodejs-service-e2e-testing` |
| TypeScript Fastify 5.x | `fastify.md + fastify-expert` поверх обязательной пары `typescript_core.md + typescript-core`: plugins, HTTP contracts, schemas, security, lifecycle и framework tests |
| TypeScript Node-RED contrib и runtime testing | `node_red_contrib.md`, `node-red-contrib-expert`, canonical `node-red-postbuild.mjs`, `node_red_contrib_testing.md`, `node-red-contrib-testing` поверх обязательного `typescript-core` |
| Vue 3 + TypeScript + Vite | `vue3-typescript-vite-expert`, `vue-svg-graphics-expert`, `vue-router-expert`, `pinia-expert`, `vueuse-expert` |
| Vue testing и browser E2E | `vitest-vue-testing`, `vue-router-testing`, `pinia-testing`, `vueuse-testing`, `vue-playwright-e2e-testing` |
| Проектирование интерфейсов по Apple HIG | `apple_design.md`, `apple-hig-design` — рекомендации для native Apple, Android-адаптаций и Web (обязательный skill для Android UI/UX), независимые от фреймворка |
| Styling и UI validation | `css-expert`, `css-animation-expert`, `scss-expert`, `tailwind-expert`, `ui-ux-review`, `playwright-ui-checks-mcp` |
| Jira Data Center 8.22.x | `jira_data_center.md`, `jira-data-center` |
| Obsidian | `obsidian-mcp-core`, `obsidian-llm-wiki`, `obsidian-taskbook` |

Наличие технологии в `.codex/project.template.md` само по себе не означает наличие отдельного rule или skill-пакета. Фактическим источником перечня материалов служат `.codex/rules/` и `.agents/skills/`.

## Качество комментариев к коду

Для обязательного и содержательного документирования исходников используйте пару `.codex/rules/code_comment_quality.md` + `code-comment-quality`. Это **взаимная hard dependency**: оба материала должны быть скопированы и явно активированы через `CODEX_PROJECT.md`; для проверки нужен `material_dependencies.md`. При первоначальной настройке проекта с исходным кодом рекомендуем включать оба. Наличие файла или упоминание комментариев в задаче не заменяет активацию. В существующих проектах нужно обновить профиль отдельно; эта версия шаблона не меняет их автоматически.

`.agents/skills/code-comment-quality/references/documentation-patterns.md` описывает выбор уровня и глубины документации; `examples-and-antipatterns.md` содержит сопоставление недостаточных и достаточных объяснений на Python, Go, TypeScript, C#/XML, C, C++/Qt и SQL. Каждая функция/метод, включая короткие и приватные, должна иметь собственный документирующий блок. Каждое поле, константа и переменная (в том числе локальные, временные и переменные циклов) должны быть объяснены индивидуально либо в групповом блоке, прямо перечисляющем имена и назначения. Параметры можно раскрыть внутри блока функции. Используются применимые примеры, а не одинаковый шаблон для всех методов. Комментарии предназначены для разработчика: они должны понятным языком объяснять реальные действия, причины и последствия, а не воспроизводить чек-листы агента, буквальные кальки английских фраз или искусственно усложнённые формулировки. В сопоставительных примерах разобраны различные роли классов (выполняющий операцию компонент и объект данных), а также методы с описаниями вида «Открыть/Закрыть/Заменить». Эти ситуации иллюстрируют переносимые принципы формулирования комментариев, а не правила для конкретной библиотеки или класса. При написании русских docstring нужно различать класс с поведением, класс данных, метод и поле; предпочитать естественное описание подтверждённого поведения, а не механически заменять грамматические формы. Точные технические термины сохраняются там, где без них объяснение потеряет смысл. Ревью отдельно проверяет **наличие документации у всех объявлений** в затронутых функциях/типах и достоверность, полноту, понятность содержания; отсутствие комментария не допускается ни по размеру, ни по названию элемента. Изменения не распространяются автоматически на остальной репозиторий; вне установленной области задачи массовая переработка комментариев запрещена. `comment-language-audit` отдельно отвечает за естественный язык и не активируется этой парой.

## Context7 documentation

`context7_documentation.md` — опциональное cross-cutting правило для получения актуальной или version-specific технической документации через Context7 MCP.

- правило активируется через `Active Rules` и не активирует предметные skills или rules;
- Context7 дополняет активные материалы и не является их hard dependency;
- применимая версия и фактическая конфигурация определяются из project/runtime evidence, а Context7 используется только для retrieval документации;
- для version-sensitive поведения проверяются корректные library/source/version и не допускается молчаливая подмена на `latest`;
- при недоступности или недостаточном покрытии Context7 используются curated official sources или прямая официальная документация;
- security, Jira Data Center и Obsidian сохраняют собственные source-of-truth и workflow boundaries.

## C — переносимые языковые и инженерные профили

- `c_core.md + c-core` — самостоятельная основа ISO C: C90/C99/C11/C17/C23, модель объектов, указатели, время жизни и владение ресурсами, UB, checked arithmetic, буферы/строки, структуры данных, архитектура/API, ABI/FFI, compiler/IDE diagnostics. C23 (ISO/IEC 9899:2024) — актуальная опубликованная редакция на дату исследования 09.12.2026, но не обязательный таргет; C2y остаётся исследовательским. Проверяются effective per-TU dialect, compiler, libc/SDK, hosted/freestanding, архитектура и расширения.
- `c_concurrency.md + c-concurrency` — потоки, блокировки, атомарные операции, memory ordering, happens-before, безопасное завершение и освобождение ресурсов; ISO C/POSIX/Win32 только по выбранному API. Базовые требования race freedom остаются в core.
- `c_testing.md + c-testing` — независимые оракулы, существующий test runner, failure injection, ASan/UBSan/TSan/LSan/MSan и bounded local fuzzing по разрешённым конфигурациям; отсутствие находок не доказывает отсутствие дефектов.
- `c_build.md + c-build` — C-specific compiler/linker, ABI, Make/Meson/иной build, cross-compilation, diagnostic context и измеряемая оптимизация. Общая механика CMake принадлежит независимо выбранной паре `cmake_core.md + cmake-core`; CMake не является hard dependency `c-build`. `c_style.md + c-style` — проектные идиомы, scoped formatting, сохранение публичных имён и ABI.
- Каждый из четырёх overlays требует независимо активную пару `c_core.md + c-core`; overlays не требуют друг друга. Базовый навык может быть выбран самостоятельно без своего правила, но dependent overlays требуют оба core-материала. Активируйте exact rule/skill entries, stack profiles или enabled sections из шаблона, валидируйте closure через `material_dependencies.md`. Наличие инструмента/файла или упоминание C не активирует профиль.
- Ни C++, ни Qt, ни Go/JNI, CMake, сторонний test framework или конкретный IDE/analyzer не являются обязательными зависимостями C. При смешанном проекте разделяйте фактические C/C++ translation units и явно активируйте соответствующие материалы. Compiler/libc/SDK/runner — runtime/tool requirements, не material dependencies.
- Для VS Code/CLI используйте подтверждённый per-TU context и проектные команды. Нет автоматических установок, upgrades, broad format, suppressions, глобального hardening, нового allocator или lock-free design. Сохраняются существующие request routing, управление временными ресурсами и optional code-comment-quality pair.
- Первичные источники: [WG14 projects](https://www.open-std.org/jtc1/sc22/wg14/www/projects.html), [SEI CERT C](https://cmu-sei.github.io/secure-coding-standards/sei-cert-c-coding-standard/), [GCC](https://gcc.gnu.org/projects/c-status.html), [Clang](https://clang.llvm.org/c_status.html), [MSVC](https://learn.microsoft.com/en-us/cpp/overview/visual-cpp-language-conformance), [POSIX](https://pubs.opengroup.org/onlinepubs/9799919799/). Подробная версия/границы источников в `c-core/references/official-sources.md` и source indexes overlays. Публичные WG14 drafts не являются гарантированно идентичными ISO editions; CERT web materials развиваются. Проверяйте точные версии и спорные контракты.

## CMake — независимая основа сборки

- `cmake_core.md + cmake-core` — язык CMake, policies, target graph и usage requirements, генераторы/presets, toolchains, dependencies, generated sources, compilation database/File API, CTest, install/export, CPack, производительность сборки и CI. Навык не требует C/C++/Qt; правило требует независимо активный `cmake-core`. Применяйте документы конкретной версии CMake, а не навязывайте latest. [Официальная документация](https://cmake.org/cmake/help/) и `cmake-core/references/official-sources.md`.
- Примеры независимых stack profiles: только CMake — `cmake-core`; C + CMake — `c-core`, `c-build`, `cmake-core`; C + Make/Meson — `c-core`, `c-build`; C++ + CMake — `cpp-core`, `cmake-core`, `cpp-cmake`; смешанный C/C++ — обе языковые базы и выбранные build overlays. Qt — отдельно по фактическим требованиям. При exact rule/skill activation выбирайте все обязательные пары независимо; file presence или установка CMake не активирует материалы.
- **Обновление существующих C++ CMake проектов:** идентификаторы `cpp-cmake` и `cpp_cmake.md` сохранены, но их hard dependencies теперь включают `cmake-core` и `cmake_core.md`. При явно разрешённом обновлении синхронизируйте новые и изменённые материалы вместе, явно активируйте новую пару в `CODEX_PROJECT.md` (либо точный stack profile), перенесите общие поля старого C++ CMake Profile в CMake Profile по фактическим данным, удалите только устаревшие заменённые references и проверьте closure через `material_dependencies.md` до использования. Не активируйте материалы молча; частично обновлённый профиль без новых зависимостей невалиден. C-only не требует C++.
- **Обновление существующих C-проектов:** если `c-build` применяется с CMake, для дальнейших работ с механикой CMake при согласованном обновлении синхронизируйте и независимо активируйте `cmake_core.md + cmake-core`, перенесите общие настройки в CMake Profile и оставьте в C Build Profile C-specific контекст. Не добавляйте CMake в Make/Meson-only проект. Отсутствие CMake-пары не нарушает hard dependencies `c-build`, но не разрешает применять отсутствующие/неактивные CMake-материалы.
- Configure, generate, build (включая повторную конфигурацию), test, install и package могут выполнять код и менять состояние; используйте только разрешённые проектные команды. Не добавляйте загрузки зависимостей, новый toolchain, упаковку или deployment без запроса.

## C++17+ и Qt 6 — переносимые профили (VS Code)

- OBS Studio 33.0.1 служит **проверенным ориентиром** C++17/C17 (без GNU extensions), но ни OBS, ни его SDK не являются базовым таргетом/зависимостью правил. Если целевой проект использует иной подтверждённый стандарт C++, применяется именно он.
- `cpp_core.md + cpp-core` — базовый экспертный профиль; `cpp_style.md + cpp-style`, `cpp_cmake.md + cpp-cmake` и `cpp_testing.md + cpp-testing` — независимые опциональные профили, требующие активную C++-базу; `cpp-cmake` дополнительно требует независимо активную пару `cmake_core.md + cmake-core`. Наличие CMake/CTest/clangd не активирует их автоматически.
- `qt_core.md + qt-core` — Qt 6 overlay поверх C++; `qt_widgets.md + qt-widgets` и `qt_quick_qml.md + qt-quick-qml` — независимые UI-профили. `qt_testing.md + qt-testing` требует и `cpp-testing`, и `qt-core`. Проверяйте полное замыкание hard dependencies через `material_dependencies.md`.
- VS Code — целевая IDE; активный диагностический провайдер (cpptools/clangd/другой), доступный агенту LSP или CLI, CMake target/preset, генератор и набор анализаторов выбираются **при универсальной прединициализации выше**. В готовом CODEX_PROJECT.md фиксируется результат. Отсутствие прямого доступа к VS Code Problems не заменяется заявлением об идентичной CLI-диагностике.
- Clazy, Qt Documentation MCP, QML Preview MCP, GDB/LLDB/CDB, sanitizer/profiler и сторонние линтеры остаются опциональными инструментами. Не устанавливайте и не запускайте их без соответствующего проекта, toolchain и разрешённой области действия. Дополнительные Qt minor/patch или C++20+ особенности всегда проверяются по фактическому SDK и компилятору.
- Использованы идеи из официального проекта **The Qt Company**: https://github.com/TheQtCompanyRnD/agent-skills (qt-cpp-review, qt-cmake-project, qt-qml, qt-qml-review, qt-qml-test/test-run). Они проанализированы в `.agents/skills/qt-core/references/qt-company-skill-assessment.md`. Сценарии контроля перенесены в собственные reference-материалы; внешние скрипты и субагентные протоколы не копируются, поскольку должны соблюдать наш request routing, доказательное ревью и управление субагентами. Внешние материалы можно подключать отдельно при согласовании лицензии и рабочей среды.


### Исходящие HTTP-клиенты C++ и Qt 6

- `cpp_http_client.md + cpp-http-client` — отдельный профайл исходящего C++ HTTP-клиента, с обязательной активной парой `cpp_core.md + cpp-core`. Использует уже выбранную проектом библиотеку (libcurl, cpr или другую) и фактические версии/компилятор; не добавляет сетевых зависимостей автоматически.
- `qt_http_client.md + qt-http-client` — Qt Network поверх базового C++ HTTP-контракта; требует активных пар `cpp_http_client.md + cpp-http-client` и `qt_core.md + qt-core`. Для Qt по умолчанию предпочитается существующий `QNetworkAccessManager`, а не второй libcurl/cpr-стек. `QNetworkRequestFactory` и `QRestAccessManager` доступны начиная с Qt 6.7, поэтому не требуются для старых Qt 6.
- Оба профиля покрывают HTTP/1.1/2, negotiated protocol, TLS/redirect/timeout, per-operation retries с ограничением попыток и подтверждённой идемпотентностью, размер/время ответа, потоковую обработку и тестирование. Наличие поддержки HTTP/2 не доказывает фактического использования — для Qt проверяется `Http2WasUsedAttribute` ответа.
- Для SSE **не выбирается отдельная библиотека**. `.agents/skills/cpp-http-client/references/sse-protocol.md` описывает формат `text/event-stream`, курсор `Last-Event-ID`, `retry:` и условия остановки, а `.agents/skills/qt-http-client/references/sse-streaming.md` — чтение `QNetworkReply::readyRead()`, bounded parsing и асинхронное переподключение `QTimer`. HTTP retry и SSE reconnect независимы; SSE активируется только при задаче на потоковые события.
- Никакого нового универсального retry/cache/rate-limit framework, самостоятельного сервера, SDK, Qt extension или фонового процесса из-за активации профиля. Параметры и разрешённые команды берутся из итогового `CODEX_PROJECT.md`; первичная идентификация доступных инструментов остаётся только в универсальном разделе прединициализации выше.

## Kotlin — переносимые языковые и асинхронные профили

- `kotlin_core.md + kotlin-core` — основа языка: идиоматический Kotlin, типизация/null safety, моделирование состояния, API/архитектура, Java interop (только JVM/Android), владение ресурсами, версии и диагностика. Не требует kotlinx.coroutines или Android.
- `kotlin_coroutines.md + kotlin-coroutines` — structured concurrency, владение Job/scope, dispatcher и блокирующие API, отмена/таймауты, supervision, синхронизация и callback/channel lifecycle. Требует активную базовую пару Kotlin.
- `kotlin_flow.md + kotlin-flow` — cold/hot Flow, StateFlow (atomic update, equality/conflation), SharedFlow (replay/overflow), операторы, sharing, backpressure и освобождение callback-ресурсов. Требует активную пару coroutines и транзитивно core.
- `kotlin_testing.md + kotlin-testing` — независимый профиль тестирования поверх core: kotlin.test и выбранный runner, независимые оракулы, изоляция и очистка ресурсов. Для coroutines/Flow-specific guidance нужны отдельно активные соответствующие пары; синхронные проекты не обязаны подключать асинхронные библиотеки.

Профили активируются через точные записи Active Rules/Active Skills, Active Stack Profiles или включённые секции с точной парой. Проверяйте полное замыкание hard dependencies через `material_dependencies.md`; наличие библиотеки, SDK или skill-файла само по себе не активирует материалы. Базовый навык может использоваться без собственного правила при независимом выборе, но для зависимых профилей правило core обязательно. Kotlin compiler, stdlib, kotlinx.coroutines, Gradle/Maven, test libraries и анализаторы — runtime/tool requirements, а не hard material dependencies. Не устанавливайте их автоматически.

Фиксируйте фактические compiler, languageVersion/apiVersion, stdlib, platform/source sets, build tool/plugin и эффективные параметры компиляции; для JVM/Android различайте build/toolchain/runtime JDK и bytecode target, учитывайте AGP/Android API при наличии. Rolling documentation и экспериментальные API проверяются по используемым версиям.

Kotlin Language Server JetBrains, IDE inspections, detekt/ktlint, coroutine debugger и инструменты покрытия/профилирования опциональны: выберите действующий провайдер и доступный интерфейс при прединициализации, укажите ограничения и команды в `CODEX_PROJECT.md`. Успешная компиляция не означает чистые IDE diagnostics; недоступная обязательная проверка — NOT VERIFIED. JVM debug agent не считается Android-инструментом.

Официальные источники: [Kotlin Coding Conventions](https://kotlinlang.org/docs/coding-conventions.html), [Language guide](https://kotlinlang.org/docs/home.html), [Library authors' guidelines](https://kotlinlang.org/docs/api-guidelines-introduction.html), [Coroutines guide](https://kotlinlang.org/docs/coroutines-guide.html), [kotlinx.coroutines API](https://kotlinlang.org/api/kotlinx.coroutines/), [kotlinx-coroutines-test](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-test/). Подробные тематические материалы и источники находятся в references/ каждого пакета; применяются только к релевантной задаче.

Android, Compose, ViewModel, lifecycle scopes, Ktor и другие фреймворки не активируются автоматически. Общие Kotlin-профили не навязывают MVVM/MVI/Clean Architecture, DI-фреймворки, фиксированную версию языка, сторонние библиотеки или новые субагентные роли.

## Android — SDK, сборка, UI, native, VPN и безопасность

Android-профили дополняют языковые материалы и выбираются независимо. Базовые правила обязательны только в указанных hard dependencies; ни наличие SDK, ни библиотека, ни упоминание Android не активируют материал.

| Rule + skill | Предметная область | Обязательные материалы |
| --- | --- | --- |
| `android_core.md + android-core` | SDK, Activity/Fragment/Service, lifecycle, ViewModel, Hilt, Room, DataStore, permissions, state, connectivity | `kotlin_core.md + kotlin-core` |
| `android_gradle.md + android-gradle` | AGP, Kotlin DSL, built-in Kotlin, catalogs/BOM, locking/verification, variants, R8, APK/AAB, CI | Нет |
| `android_compose.md + android-compose` | Compose/Material 3, UDF, hoisting, effects, stability, navigation, adaptive layouts, accessibility | `android_core.md + android-core` |
| `android_ui_ux.md + android-ui-ux` | Дизайн, UX, Material 3/Expressive, доступность, адаптивность, дизайн-токены, адаптация HIG | `apple-hig-design` (только skill) |
| `android_testing.md + android-testing` | Unit/instrumentation, Compose/Espresso, UI Automator, ADB, эмуляторы, Logcat, физические устройства | `android_core.md + android-core`, `kotlin_testing.md + kotlin-testing` |
| `android_ndk_jni.md + android-ndk-jni` | JNI/ART, C ABI, ELF/ABI, references, native threads, memory/FD, 16-КБ страницы | Нет |
| `android_vpn.md + android-vpn` | VpnService/VpnManager, TUN, protect, split routing/DNS, FGS, reconnect, Doze, leak checks | `android_core.md + android-core`, `android_security.md + android-security`, `network_core.md + network-core` |
| `android_security.md + android-security` | Keystore, secrets, permissions, IPC, TLS, Network Security Config, backup/restore, MASVS | `android_core.md + android-core` |

Каждое правило требует свой skill. Для зависимых Android-профилей активируйте **все** требуемые материалы (точные skills и rules), включая транзитивные зависимости, через точные Active Rules/Active Skills, Active Stack Profiles или enabled sections из шаблона; проверяйте `material_dependencies.md`. Выбор skill сам по себе не активирует его rule; обязательность rule определяется явно объявленными hard dependencies. При разрешённом обновлении целевого проекта копируйте новые выбранные пакеты целиком и синхронизируйте профиль по фактическому стеку. Не включайте все Android-профили по умолчанию и не изменяйте существующий профиль без разрешения.

- Для `android-ui-ux` независимо выберите `apple-hig-design` в Active Skills, скопируйте оба полных skill-пакета и validator `material_dependencies.md`. `apple_design.md`, `android-core`, `android-compose`, `android-testing`, `ui-ux-review` остаются опциональными. Профиль подходит и для Android Views, и для design-only задач; никакой toolkit, миграция Material или браузерная проверка не подразумевается. В Android UI/UX Profile задайте фактические design contract, формы окон, accessibility baseline, состояния и evidence policy. Android platform constraints имеют приоритет над имитацией iOS. [Android Design](https://developer.android.com/design/ui/mobile), [Material 3](https://m3.material.io/), [WCAG2ICT](https://www.w3.org/TR/wcag2ict/).
- Для Kotlin + Compose с Flow выбираются также `kotlin-coroutines` и `kotlin-flow` и их rule-пары; `android-gradle` и `android-testing` — по реальным сборочным и тестовым задачам. Для Android Views Compose не нужен. Hilt, Room, DataStore и WorkManager — варианты по потребности, а не обязательные библиотеки.
- Для JNI + C выбирайте `c-core` и применимые C-профили, C++ — отдельно при фактическом C++, CMake — `cmake-core`, C++ CMake — `cpp-cmake` по выбранной сборке. Go c-shared дополнительно требует явно выбранные Go/C/CGO материалы согласно их собственным зависимостям. JNI отвечает за JVM references, ART и Android ABI, CGO — за Go/C; остановка VPN-сессии не разрешает выгрузку Go runtime.
- При обновлении ранее выбранного Android VPN профиля необходимо явно скопировать и активировать новую обязательную пару `network_core.md + network-core` и проверить полное замыкание зависимостей. Это изменение activation contract; один лишь перенос обновлённого `android-vpn` без его новых зависимостей недостаточен. `network-dataplane` и протокольные overlays остаются опциональными.
- Для VPN с системным IKEv2 native-профиль не обязателен. VpnService, VpnManager, TUN ownership, dynamic routes и fail-open/fail-closed оцениваются по реальным публичным API, backend и требованиям. BGP, ICMP preconditions или конкретный протокол не подразумеваются.
- Фиксируйте фактические minSdk/targetSdk/compileSdk, API/device/ABI, AGP/Gradle/JDK/KGP, built-in Kotlin mode, SDK/NDK и библиотечные версии. Version Catalog не заменяет locking/verification. AGP 9+ проверяйте по release-specific migration docs; не навязывайте latest.
- В Android SDK/NDK/Gradle и тестовых командах учитывайте side effects (скачивание SDK/артефактов, лицензии, установка APK, изменение device settings). Указывайте явно разрешённые команды, устройства/serial, варианты, владельцев процессов и cleanup. Не останавливайте чужой ADB/Gradle/эмулятор. Сборка и previews не доказывают runtime acceptance; отсутствие обязательной проверки — NOT VERIFIED.
- Для native поставки проверяйте каждый SO, ELF PT_LOAD, ZIP alignment финальных APK/splits и фактическое выполнение на требуемом 4/16-КБ runtime. Для VPN — реальный трафик IPv4/IPv6/DNS/маршрутизацию и состояние при отказе; для security — actual release variant, IPC/TLS/Keystore/backup по threat model.

Первичные источники: [Android architecture](https://developer.android.com/topic/architecture/recommendations), [AGP](https://developer.android.com/build/releases/gradle-plugin), [built-in Kotlin](https://developer.android.com/build/migrate-to-built-in-kotlin), [Gradle](https://docs.gradle.org/current/userguide/userguide.html), [Compose](https://developer.android.com/develop/ui/compose), [Android testing](https://developer.android.com/training/testing/fundamentals), [JNI](https://developer.android.com/ndk/guides/jni-tips), [16 KB](https://developer.android.com/guide/practices/page-sizes), [VPN](https://developer.android.com/develop/connectivity/vpn), [Keystore](https://developer.android.com/privacy-and-security/keystore), [OWASP MASVS](https://mas.owasp.org/MASVS/). В каждом новом пакете есть тематические references, review-checklist и official-sources; используйте документы применимой версии и реальный проектный контекст.

## Сетевое программирование — независимые профили

`network-core` — языково- и платформенно-независимые протокольные и I/O-инварианты. `network-dataplane` — архитектурная надстройка для фактического Packet Flow: forward/reverse/local/inner/outer, policy gates, согласованный FIB, lifetime, flow invalidation, fast path и конечный egress. Она не реализует BGP, VPN, DNS, NAT или пользовательский стек вместо их владельцев. RouterOS Packet Flow — концептуальный пример, а не обязательный порядок стадий.

| Rule + skill (также точный ID Active Stack Profiles = имя skill) | Покрытие | Hard dependencies |
| --- | --- | --- |
| `network_core.md + network-core` | IPv4/IPv6, TCP/UDP/ICMP, NAT, sockets, MTU/MSS, routing, TUN/TAP, parser and buffer contracts | Нет |
| `network_dataplane.md + network-dataplane` | Packet Flow, ingress/egress, local/reverse traffic, FIB consistency, flow lifecycle, tunnel/relay, fast-path and leak prevention | `network-core` (только skill) |
| `ipsec_strongswan.md + ipsec-strongswan` | IKEv1/v2, libcharon/libipsec, SA/selectors, NAT-T, rekey, crypto policy and licensing | `network_core.md + network-core`, `c_core.md + c-core` |
| `lwip_expert.md + lwip-expert` | lwIP port, raw/netconn/socket, pbuf, timers, PCB, PPP/L2TP | `network_core.md + network-core`, `c_core.md + c-core` |
| `wireguard_go.md + wireguard-go` | wireguard-go Device/Peer, tun.Device, conn.Bind, AllowedIPs, handshake and handover | `network_core.md + network-core`, `go_core.md + go-core` |
| `network_bgp.md + network-bgp` | BGP sessions, policies, RIB/FIB, GoBGP, BART, update/withdraw, reconciliation | `network_core.md + network-core` |
| `gvisor_netstack.md + gvisor-netstack` | Standalone userspace stack, endpoints, PacketBuffer, TCP/UDP forwarders and relay | `network_core.md + network-core`, `go_core.md + go-core` |
| `network_dns.md + network-dns` | DNS roles, miekg/dns, UDP/TCP, DoH/DoT/DoQ, caching, bootstrap, split DNS and leak checks | `network_core.md + network-core` |
| `network_testing.md + network-testing` | Isolated network tests, namespaces, netem, captures, interoperability, load and cleanup | `network_core.md + network-core` |

Каждое правило требует свой skill. У семи зависимых предметных профилей (IPsec, lwIP, WireGuard, BGP, gVisor, DNS, testing) обязательна пара `network_core.md + network-core`; C/Go-пары обязательны только в указанных строках. У `network-dataplane` единственная hard dependency — `network-core` (skill), отдельное правило ядра не подразумевается. Никакой rule не активируется лишь от наличия файла или выбора самостоятельного skill. Проверяйте все транзитивные зависимости через `material_dependencies.md` и явные активации. Runtime dependencies, языки для опциональных библиотек, привилегии и версии инструментов — факты выбранного проекта, не неявные material dependencies.

Пример **skill-only** для анализа архитектуры Data Plane:
```markdown
## Active Skills
- network-core
- network-dataplane
```
Скопируйте оба skill-пакета, обязательный bootstrap/request routing и `.codex/rules/material_dependencies.md`; это фрагмент существующего `CODEX_PROJECT.md`, а не полный профиль. Для применения обоих rules отдельно добавьте `network_core.md` и `network_dataplane.md` в Active Rules, либо выберите обе точные пары через Active Stack Profiles. Если нужен только `network_dataplane.md`, активируйте его вместе с обоими skills; core-rule при таком варианте не обязателен. Для WireGuard Go добавьте `wireguard-go`, `wireguard_go.md`, `network_core.md + network-core` и `go_core.md + go-core` независимо. Не включайте остальные профили автоматически.

В `.codex/project.template.md` имеются `Network Core Profile`, `Network Data Plane Profile`, `IPsec strongSwan Profile`, `lwIP Expert Profile`, `WireGuard Go Profile`, `Network BGP Profile`, `gVisor Netstack Profile`, `Network DNS Profile` и `Network Testing Profile`. Фиксируйте фактические версии, I/O и владение, допустимые выходы, маршруты/источники, fallback, DNS/IPv6, MTU, тестовые среды и ограничения только там, где они применимы. Не задавайте автоматически BGP, TUN, conntrack, фиксированный MTU, max-prefix, привилегии или DNS transport. Обновляйте существующий профиль только в разрешённом scope.

- `network-bgp` ведёт протокол, RIB и маршрутные политики; `network-dataplane` при независимой активации отвечает за согласованное применение решений на packet path, включая очереди и строгий egress при ужесточении политики. BART не заменяет BGP RIB. GoBGP/BART и miekg/dns — опциональные Go-интеграции; для Go-кода отдельно выбирайте Go материалы.
- `android-vpn` определяет OS/user policy, VpnService/VpnManager, protect/bind, TUN и lifecycle. `ipsec-strongswan`, `lwip-expert`, `wireguard-go`, `gvisor-netstack` отвечают за конкретные engines, API и версии. `go-cgo`/`android-ndk-jni` — границы языков и runtime, не network ownership вместо протокольного API.
- IKEv1 — явно разрешённая legacy-совместимость (RFC 9395), а не современный default; L2TP сам по себе не шифрует PPP. Проверяйте возможности фактического IPsec backend до выбора архитектуры: проверенный upstream strongSwan `libipsec` поддерживает ESP tunnel mode, но отклоняет transport mode, AH, ESN и IPComp; это блокирует обычный L2TP/IPsec transport-mode сценарий без подходящего подтверждённого backend. Официальный Android-клиент strongSwan поддерживает только IKEv2 и не поддерживает PSK, что не является общим ограничением протокола IKEv2. Проверяйте лицензии фактически включаемых компонентов strongSwan/lwIP/WireGuard/GoBGP/BART/gVisor/miekg/dns и выбранные релизы, не предполагайте право распространения.
- `network-testing` — опциональный сетевой слой проверки; `go-testing`, `c-testing`, `android-testing` сохраняют свои области. Никакие live VPN, host routing/firewall, privileged netem, BGP announcements, production endpoints или captures не разрешаются одной активацией. Build, handshake, ping и статическое ревью не доказывают отсутствие leaks или работоспособность всего data plane. Отсутствующие обязательные проверки — NOT VERIFIED.
- В каждом пакете: сфокусированные references, review-checklist и official-sources. В `network-dataplane` — также диаграммы и статические review fixtures; это не автоматический harness.

Первичные источники: [IETF RFC](https://www.rfc-editor.org/), [Linux networking](https://docs.kernel.org/networking/), [RouterOS Packet Flow](https://manual.mikrotik.com/docs/firewall-and-quality-of-service/packet-flow-in-routeros/), [strongSwan](https://docs.strongswan.org/docs/latest/), [lwIP](https://github.com/lwip-tcpip/lwip), [WireGuard](https://www.wireguard.com/protocol/), [GoBGP](https://github.com/osrg/gobgp), [BART](https://github.com/gaissmai/bart), [gVisor](https://gvisor.dev/docs/architecture_guide/networking/), [miekg/dns](https://github.com/miekg/dns), [iperf3](https://software.es.net/iperf/). Используйте фактические релизы, актуальные обновления RFC и оговорки в `official-sources.md`.

## Профили C# и Unity 6.3

Профили разделяют зоны ответственности: язык C#, стиль кода, Unity runtime, инструменты Editor, тестирование и автоматизацию.

- `csharp_core.md + csharp-core` — framework-neutral C# с обязательным определением фактической language/runtime boundary до выбора синтаксиса и API.
- `csharp_style.md + csharp-style` — `.editorconfig`-first naming/formatting/IDE style policy. Existing project configuration имеет приоритет над переносимыми defaults; Unity serialized/reflected/framework contracts нельзя ломать косметическим rename.
- `unity_core.md + unity-core` — version-bounded профиль Unity 6.3 / `6000.3.x` с priority baseline `6000.3.24f1`: serialization, `UnityEngine.Object` semantics, lifecycle, Enter Play Mode/domain reload, `Awaitable`/thread affinity, assemblies и evidence-based performance.
- `unity_editor.md + unity-editor` — Editor-only overlay: `SerializedObject`/`SerializedProperty`, Undo, prefab/scene/asset authoring, AssetDatabase/importers и Editor UI/lifecycle.
- `unity_testing.md + unity-testing` — Unity Test Framework boundary selection, EditMode/PlayMode, engine-lifecycle tests, isolated scenes/assets/state cleanup; при активном `unity-cli` открытый reachable Editor валидируется через live MCP/Pipeline, а batch `unity test` остаётся для CI/headless/no-live-Editor workflows.
- `unity_cli.md + unity-cli` — независимый automation/validation overlay для официального Unity CLI. Priority baseline — `1.0.0-beta.10`; для agent-driven работы с уже открытым Editor приоритетен встроенный `unity mcp` (или эквивалентный `unity command`), а commands/options и Editor/Pipeline schemas определяются через live machine-readable discovery, а не по памяти.

Hard dependencies существуют только между repository materials. Unity Editor/CLI/package/module/runtime versions являются runtime/tool requirements и проверяются owning profile по project/runtime evidence; они не активируют rules или skills.

`unity-cli` не является hard dependency Unity runtime/Editor/testing. Проекты без CLI остаются валидными и используют свои Editor/batch/CI workflows. Vendor skills из Unity CLI/Pipeline/plugins являются optional supplemental material.

`unity mcp` не вводит отдельную модель автоматизации: он экспортирует команды подключённого Editor/Pipeline как MCP tools. Поэтому live MCP и `unity command` используют одну политику target/schema/side effects; `unity mcp configure` рассматривается отдельно как изменение локальной конфигурации agent client.

Unity CLI может одной командой затрагивать проект, локальную development environment и remote/cloud state. Поэтому `request_routing.md` содержит отдельный `local-environment-only` gate, а операция классифицируется по реальному side effect, не по имени CLI-команды.

## Профили Blender 5.2 и Blender → Unity

Профили Blender разделяют создание ассетов и автоматизацию редактора; предметные области подключаются независимо.

- `blender_core.md + blender-core` — version-bounded база Blender 5.2.x с priority baseline `5.2.2 LTS`: data-block ownership, `bpy`, context/modes, BMesh, transforms, evaluated depsgraph, Undo, save/file state. Для обычной работы в открытом Blender отдельный `pip install bpy` не требуется: `bpy` принадлежит embedded Python Blender.
- `blender_modeling.md + blender-modeling` — mesh/topology/modifiers, normals/smoothing, UV geometry, origins/transforms, high/low и source LOD workflows. Профиль требует `blender-core`.
- `blender_materials_texturing.md + blender-materials-texturing` — Images, Shader Nodes/lookdev, texture painting, baking, color spaces, normal maps, masks и channel packing. Профиль требует `blender-core`.
- `blender_rigging_animation.md + blender-rigging-animation` — Armatures, skinning/weights, constraints, IK/FK, Shape Keys, drivers, Blender 5.2 Actions/Slots, NLA и animation baking. Профиль требует `blender-core`.
- `blender_mcp.md + blender-mcp` — независимый automation overlay для официального Blender Lab MCP. Priority baseline — `1.0.3`; для уже открытого файла используется live Editor first, dedicated summary/docs/screenshot tools применяются для inspection, а сложное authoring выполняется ограниченными `execute_blender_code` вызовами через `bpy`/BMesh. Upstream `WeakSandboxForLLM` не рассматривается как security boundary.
- `blender_unity.md + blender-unity` — Blender-side integration overlay для Blender 5.2.x → Unity 6.3 / `6000.3.x`, priority baseline `5.2.2 LTS → 6000.3.24f1`: FBX/interchange, physical scale, axis conversion, meshes/normals/UV, texture/material semantics, rigs/animation/Blend Shapes, LOD и proportional import validation. Профиль требует `blender-core`, но `unity-editor`/`unity-cli` остаются optional coordination и отвечают только за Unity-owned state.

Hard dependencies существуют между repository materials, а Blender executable, embedded Python, official MCP server/add-on и Unity Editor являются runtime/tool requirements. Они проверяются owning profile по project/runtime evidence и не активируют rules/skills автоматически.

Предметные Blender-профили не требуют друг друга без необходимости. Например, modeling-only задача может активировать `blender-core + blender-modeling`, а material/bake задача — `blender-core + blender-materials-texturing`. `blender-mcp` добавляется только когда агент действительно управляет Blender через официальный MCP.

Unity-specific данные остаются на своей стороне границы: Blender отвечает за source authoring/export preparation, Unity — за ModelImporter/TextureImporter, runtime Materials/Shaders, Avatar/AnimationClip settings, Prefabs, colliders и `LODGroup`.

## Профиль TypeScript Fastify 5.x

Пакет `fastify.md + fastify-expert` предназначен для TypeScript-authored HTTP API/сервисов Fastify 5.x на Node.js. JavaScript-only, другие major-версии и framework-owned adapters (например, NestJS) не входят в переносимый профиль; миграция не выполняется автоматически.

- Выберите `fastify` и `typescript-core` в Active Stack Profiles либо активируйте exact rule/skill pairs в соответствующих списках или включённом TypeScript Fastify Profile. Обе пары обязательны; `material_dependencies.md` проверяет полное замыкание. Наличие пакета, файла или упоминания технологии не активирует профиль.
- Зафиксируйте фактические версии Fastify, Node.js, TypeScript, плагинов, module format, runtime/build и команды в CODEX_PROJECT.md. Fastify v5 изначально требует Node.js 20+, но поддерживаемость выбранного runtime и API проверяется по конкретной версии и LTS; не навязывайте обновление.
- Используйте plugin-first composition, encapsulation, типизированные границы, runtime schemas, безопасную сериализацию, scope-aware hooks, явное управление ресурсами и проверяемые HTTP/OpenAPI contracts. TypeScript и корректная runtime validation дополняют друг друга.
- TypeBox, Swagger/Scalar, ORM, Redis, rate-limit storage, observability, autoload, CLI и build/test runner не являются обязательными runtime-зависимостями профиля; используйте выбранные проектом средства. Jest, E2E, ESLint, Prettier и code-comment quality — независимые overlays.
- Framework-specific тесты используют `fastify.inject()` или реальную сеть по проверяемому поведению; teardown освобождает только ресурсы текущего приложения/теста. Примеры, антипаттерны, checklist, официальные источники и оценка upstream-навыка находятся в `.agents/skills/fastify-expert/references/`.

## Профиль TypeScript Node-RED contrib

Пакет `node_red_contrib.md + node-red-contrib-expert` предназначен только для **TypeScript-authored custom/contrib node modules Node-RED** и всегда требует `typescript_core.md + typescript-core` как базовую языковую пару.

- runtime implementation source — `.ts`; сгенерированный `.js` является Node-RED runtime artifact и не поддерживается вручную как параллельная реализация;
- JavaScript-only Node-RED modules не активируют этот профиль и требуют отдельных project-specific материалов;
- профиль не фиксирует одну текущую версию Node-RED или Node.js: применимый support range, development/test runtime, emitted module format и build output определяются из `package.json`, lockfile, CI/runtime и других project evidence;
- `package.json -> node-red.nodes` должен указывать на JavaScript artifacts, воспроизводимо собираемые из TypeScript source; runtime/editor artifact pairing сохраняется после build/package processing;
- Node-RED framework boundaries типизируются через объявленный проектом declaration source (`@types/node-red`, project declarations или другой проверенный источник), но версия declarations не считается доказательством версии или совместимости runtime;
- generic TypeScript typing/refactoring/narrowing остаётся ответственностью `typescript-core`, а Node-RED слой добавляет framework-specific типизацию `NodeAPI`, node/config/message/credential boundaries, lifecycle, `msg`/`send`/`done`, config nodes и HTTP/editor integration;
- при отставании declaration package от подтверждённого runtime API используется минимальный project-approved augmentation/workaround вместо перевода Node-RED boundary в `any`;
- reusable domain/service logic по возможности остаётся framework-neutral TypeScript;
- build pipeline разделён на компиляцию/type-check, postbuild assembly/validation и отдельную packed-package validation; postbuild не подменяет `tsc`/другой compiler, clean, tests или package/publish lifecycle;
- активный профиль требует project-owned postbuild script или явно эквивалентный project workflow; `.agents/skills/node-red-contrib-expert/scripts/node-red-postbuild.mjs` является каноническим zero-dependency asset для копирования/адаптации, но не исполняется target-проектом напрямую;
- канонический workflow использует project-local `package.json -> node-red-build` с `sourceRoot`, `outputRoot`, `editorHtml: copy|validate-only` и явными `copy` mappings; это convention skill-пакета, а не официальный Node-RED metadata field;
- canonical `--check` проверяет существование/актуальность `.js`/`.html`, явных copy mappings и path/symlink safety без записи файлов;
- clean-before-build и packed-package validation остаются отдельными объявленными политиками, а runtime bundling не вводится без конкретной причины и compatibility evidence;
- packaged subflows и отдельный Node-RED plugin API не входят в этот профиль без самостоятельных материалов.

`node_red_contrib_testing.md + node-red-contrib-testing` — отдельный TypeScript testing overlay для поведения, зависящего от Node-RED test runtime и `node-red-node-test-helper`.

- Node-RED runtime/component tests и reusable flow fixtures пишутся на TypeScript; handwritten `.js`-копии тех же тестов не поддерживаются;
- overlay требует активный базовый TypeScript Node-RED contrib profile и использует helper для flow wiring, messages, config nodes, credentials, runtime lifecycle, registered HTTP routes и redeploy behavior;
- `@types/node-red-node-test-helper` или другой declaration source рассматривается только как static typing layer и не как helper/runtime compatibility evidence;
- Jest/Vitest/Mocha configuration, generic mocks, framework-neutral TypeScript unit tests и coverage остаются в runner/language-specific testing policy и не повторяются в Node-RED skill;
- реальные editor DOM/widgets требуют отдельного browser/UI overlay;
- packed module в отдельном Node-RED process и сценарии с реальными брокерами, БД или внешними API относятся к отдельному E2E/integration boundary;
- helper/runtime/runner API выбирается по фактически объявленным версиям, а cleanup обязан выгружать flows и останавливать helper server, если тест его запускал.

Typed runtime patterns, build/artifact workflow, canonical postbuild asset policy, Node-RED declaration policy, packaging/resources, runtime-test patterns, cleanup boundaries, review checklists и curated sources находятся в `.agents/skills/node-red-contrib-expert/` и `.agents/skills/node-red-contrib-testing/`.

## Профиль Python cashews cache

Пакет `python_cashews_cache.md + python-cashews-cache` предназначен только для Python cache на базе библиотеки `cashews`.

- пакет активируется через exact `Active Rules`, `Active Skills`, stack profile или специализированный profile section;
- Redis или memory могут быть backend библиотеки `cashews`, но direct Redis clients и NATS JetStream KV требуют отдельных материалов;
- FastAPI wiring остаётся в `python-fastapi-expert`, а cache keys, TTL, tags, invalidation, lifecycle и tests — в `python-cashews-cache`.

## Профиль Python NATS JetStream KV cache

Пакет `python_nats_kv_cache.md + python-nats-kv-cache` предназначен для распределённого Python cache, реализованного напрямую через `nats-py` и NATS JetStream Key/Value.

- профиль отделён от `python_cashews_cache.md + python-cashews-cache`, который остаётся `cashews`-specific;
- активация требует exact `Active Rules`, `Active Skills`, stack profile или включённый специализированный profile section;
- профиль фиксирует версии клиента и сервера, JetStream/account/domain, connection/auth/TLS sources, bucket ownership, TTL, limits, storage, replicas, key namespace, codec, lifecycle, invalidation и outage policy;
- bucket рассматривается как восстанавливаемый cache, а не как единственный system of record;
- mutable read-modify-write операции используют revision-based CAS и не выполняются через `get -> modify -> put`;
- bounded bulk operations допустимы только для независимых ключей с per-key результатами и partial-completion policy;
- базовый профиль не обещает multi-key transaction, не публикует напрямую в `$KV.*` и не трактует stream-level `AllowAtomicPublish` как стандартный KV batch API;
- live bucket create/reconfigure/purge/delete operations требуют отдельного `external-system-only` gate;
- unit tests дополняются integration tests с реальным JetStream-enabled NATS и изолированными buckets.

Официальные NATS и `nats.py` источники, version/feature precedence и границы stream-level возможностей перечислены в `.agents/skills/python-nats-kv-cache/references/official-sources.md`.

## Критерии выбора механизмов согласованности

Эти подходы решают разные задачи и могут сочетаться. Архитекторы рассматривают только альтернативы, применимые к фактическим требованиям и возможностям участников; перечень не означает обязательного внедрения каждого механизма.

| Механизм | Когда рассматривать | Ключевые ограничения для оценки |
| --- | --- | --- |
| Локальная транзакция / Unit of Work | Все необходимые изменения могут разделить одну транзакционную границу | Реальные границы коммита, изоляция и конкурентные конфликты |
| Saga | Многошаговый процесс с независимыми коммитами и допустимой временной несогласованностью | Восстановление после сбоев, промежуточные состояния, повторные шаги и пределы компенсации |
| TCC (Try/Confirm/Cancel) | Участники способны резервировать ресурс до подтверждения либо отмены | Срок резервирования, идемпотентность и восстановление при запоздалых или повторных фазах; не путать с подготовкой 2PC |
| 2PC/XA | Требуется строгий распределённый коммит, и все ресурсы плюс координатор поддерживают его | Подготовленные транзакции, in-doubt восстановление, длительность блокировок и стоимость координации |
| Transactional Outbox | Изменение локального состояния требует связанного с ним надёжного исходящего события | Общий локальный коммит с outbox-записью; возможны повторные публикации; polling или CDC — способы ретрансляции |
| Inbox / Idempotent Consumer | Входящие события могут приходить повторно и менять состояние | Проверенная идемпотентность; при отдельном реестре обработанных событий — атомарность маркера и бизнес-эффекта, при наличии ACK — момент подтверждения сообщения |
| Ограничения / atomic DML / CAS / блокировки / резервирования | Несколько исполнителей конкурируют за одни данные или ресурс | Фактическая СУБД, условия гонки, границы владения, таймауты и гарантии после сбоя |

CQRS, Event Sourcing и Competing Consumers относятся к иным аспектам модели данных или обработки нагрузки и не заменяют выбор транзакционных границ. Retry и Circuit Breaker относятся к отказоустойчивости вызовов: их использование оценивают отдельно с учётом повторяемости операции. Для деталей: [Saga](https://learn.microsoft.com/en-us/azure/architecture/patterns/saga), [Seata TCC](https://seata.apache.org/docs/user/mode/tcc/), [Transactional Outbox](https://microservices.io/patterns/data/transactional-outbox.html), [Idempotent Consumer](https://microservices.io/patterns/communication-style/idempotent-consumer.html), [2PC и in-doubt](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-dtco/761fc7b6-5325-4511-8c1e-241ad92e08e8).

## Переносимость database-архитектуры и границы покрытия СУБД

Выбор Saga, TCC, 2PC/XA, локальных транзакций, компенсирующих операций, Outbox/Inbox, конкурентных механизмов и хранимых процедур определяется требованиями и проверенными гарантиями, а не конкретной СУБД. Если архитекторы и `database_architect` назначены по действующим правилам проекта, они оценивают эти решения в пределах своих ролей; само наличие соответствующей технологии не требует их автоматического назначения. Общие архитектурные компетенции не означают наличия специализированного скилла для каждого SQL-диалекта.

| СУБД | Общая работа с архитектурой и ORM | Специализированное покрытие в репозитории |
| --- | --- | --- |
| SQLite | `database_architect`, `python-sqlalchemy-core`, `go-gorm` по активному стеку | `python-sqlalchemy-sqlite`, `go-gorm-sqlite-goose` (при точном совпадении стека) |
| MySQL | То же для выбранного стека | `python-sqlalchemy-mysql` только через SQLAlchemy 2.x + `aiomysql` |
| PostgreSQL | `database_architect`, `python-sqlalchemy-core` / `go-gorm` по активному стеку | Нет отдельного backend-specific скилла |
| Microsoft SQL Server | `database_architect`, `python-sqlalchemy-core` / `go-gorm` по активному стеку | Нет отдельного backend-specific скилла |
| MariaDB и другие | Общие материалы только при подходящем активном стеке | Отдельная совместимость не заявлена |

Если специального скилла нет, агент устанавливает точные СУБД/версию/редакцию, драйвер и фактическую конфигурацию, затем проверяет значимые гарантии по документации производителя и разрешённым интеграционным испытаниям. Приёмы, описанные для MySQL, SQLite или другого SQL-диалекта, можно рассматривать как варианты решения и для PostgreSQL, Microsoft SQL Server и других СУБД. Агент самостоятельно сравнивает их с альтернативами по корректности, фактической поддержке, SQL-синтаксису, транзакционным и блокировочным гарантиям, стоимости эксплуатации и сложности. Выбор и перенос приёма основаны на подтверждённых свойствах целевого стека, а не на совпадении названия технологии; активация специализированного скилла определяется профилем проекта отдельно. Непроверенное поведение обозначается как неизвестное; новый скилл или зависимость автоматически не создаётся.

Для **Microsoft SQL Server** особенно важно различать табличные подсказки `WITH (UPDLOCK)`, `WITH (HOLDLOCK)`, `WITH (ROWLOCK)`, `WITH (READPAST)` и другие `table hints`, уровень транзакционной изоляции `SNAPSHOT` (с проверкой `ALLOW_SNAPSHOT_ISOLATION`) и режим `READ COMMITTED` с `READ_COMMITTED_SNAPSHOT`. Табличная подсказка `WITH (SNAPSHOT)` относится **только к memory-optimized таблицам**, а не заменяет snapshot isolation обычных таблиц; универсальной подсказки `WITH (LOCK)` нет. Применимость и влияние hints на конкуренцию проверяют для фактической версии, режима блокировок и типа таблицы; решение об использовании принимают по подтверждённой необходимости и сравнению с альтернативами. Для хранимых T-SQL процедур отдельно оценивают `EXEC`, `TRY...CATCH`, `XACT_STATE()`, `@@TRANCOUNT`, `XACT_ABORT`, права `EXECUTE AS`, совместимость выбранного Python DBAPI (`pyodbc`/`aioodbc` при их использовании), установленной версии нативного ODBC-драйвера и поведение локального шага Saga. Не следует смешивать версии этих слоёв: Microsoft ODBC Driver 18 изменил настройки шифрования и проверки сертификата по умолчанию; отсутствие доверия к серверному сертификату не является основанием автоматически выключать его проверку.

Официальные источники для этой проверки: [SQL Server table hints](https://learn.microsoft.com/en-us/sql/t-sql/queries/hints-transact-sql-table), [SQL Server locking/row versioning](https://learn.microsoft.com/en-us/sql/relational-databases/sql-server-transaction-locking-and-row-versioning-guide), [SQL Server transaction isolation](https://learn.microsoft.com/en-us/sql/t-sql/statements/set-transaction-isolation-level-transact-sql), [SQLAlchemy SQL Server dialect](https://docs.sqlalchemy.org/en/20/dialects/mssql.html), [SQLAlchemy PostgreSQL dialect](https://docs.sqlalchemy.org/en/20/dialects/postgresql.html), [Microsoft ODBC driver version differences](https://learn.microsoft.com/en-us/sql/connect/odbc/major-version-differences). Для конкретного проекта выбирают документацию его версии и редакции.

## Профиль Python SQLAlchemy MySQL

Skill `python-sqlalchemy-mysql` предназначен для SQLAlchemy 2.x с MySQL через async driver `aiomysql` и всегда требует базовый skill `python-sqlalchemy-core`.

- профиль отделён от `python-sqlalchemy-sqlite`; SQLite-specific PRAGMA, WAL и single-writer queue не применяются к MySQL;
- активация требует `Database toolkit/ORM: SQLAlchemy`, `Active database: MySQL`, `Database driver: aiomysql` и exact `python-sqlalchemy-core + python-sqlalchemy-mysql` pair;
- runtime server family и точная версия проверяются до применения version-specific DDL, DML, locking и type behavior;
- MariaDB не считается молчаливой заменой MySQL и требует отдельно проверенной политики;
- профиль фиксирует SQLAlchemy pool budget, distinct timeout categories, InnoDB, isolation, charset/collation, SQL mode, transaction retry, migration и real-MySQL integration-test policies;
- direct `aiomysql.create_pool()` и legacy `aiomysql.sa` не смешиваются с SQLAlchemy engine ownership;
- Python runtime, отсутствующий в upstream classifiers или CI `aiomysql`, требует project-level compatibility tests вместо неподтверждённого утверждения о совместимости.

Good/bad patterns, review checklist и официальные SQLAlchemy, `aiomysql` и MySQL sources находятся в `.agents/skills/python-sqlalchemy-mysql/references/`.

## Go: язык, тестирование, HTTP API, БД и кэширование

Go представлен независимыми профилями, активируемыми только через `CODEX_PROJECT.md`:

- `go_core.md + go-core` — базовый экспертный профиль идиоматичного Go: структуры и методы, ООП через композицию, интерфейсы и method sets, zero-value, конструкторы, API/packages, ошибки и контекст, память и конкурентность, производительность, современные версии Go и критический code review. Предметные ссылки выбираются по задаче из `go-core/references/`, с полноценными Good/Bad-примерами, условиями применимости и критериями проверки. `memory-and-resource-leaks.md` отдельно описывает утечки goroutine и ресурсов, удержание Go heap, диагностику `pprof` и различия Go heap/RSS/CGO. `gopls-language-server.md` задаёт работу с семантическим поиском и диагностикой Go через существующие MCP/LSP/CLI-инструменты без привязки к IDE.
- `go_cgo.md + go-cgo` — специализированный профиль для фактической границы Go/C: pointer rules, `Pinner`, `KeepAlive`, `cgo.Handle`, allocator/lifetime, вызовы из native threads, reentrancy, сигналы, FD/OS handles, безопасная остановка компонента без выгрузки Go runtime, ABI и cross-builds, измеряемая производительность и реальные native acceptance checks. Требует независимо активные пары `go_core.md + go-core` и `c_core.md + c-core`. Активируйте обе базы и `go-cgo` явно, проверьте замыкание через `material_dependencies.md` и заполните Go CGO Profile. Наличие CGO-зависимости или `CGO_ENABLED=1` не активирует профиль. CMake, Android/JNI, C++, тестовые overlays и дополнительные инструменты не являются обязательными зависимостями. Источники и версионные ограничения: `go-cgo/references/official-sources.md`, [cmd/cgo](https://pkg.go.dev/cmd/cgo), [runtime/cgo](https://pkg.go.dev/runtime/cgo), [runtime](https://pkg.go.dev/runtime), [Go release notes](https://go.dev/doc/devel/release).
- `go_testing.md + go-testing` — стандартный пакет `testing`, table-driven тесты, `httptest`, интеграционное/E2E-тестирование, `-race`, контроль statement coverage (рекомендуемый минимум **85%**, задаётся в `CODEX_PROJECT.md` с явными исключениями), fuzzing, `testing/synctest` для Go 1.25+ и изоляция окружения. `leak-regression.md` описывает проверки отмены, завершения, повторных запусков и освобождения ресурсов; `go.uber.org/goleak` не устанавливается автоматически.
- `go_huma_v2.md + go-huma-v2` — Huma v2, проверка минимальной версии Go, router adapters, типизированные операции, входные/выходные контракты, обработка ошибок, OpenAPI 3.1/JSON Schema и контрактные тесты. Huma v2 не требует обязательного ORM.
- `go_gorm.md + go-gorm` — базовые правила GORM для репозиториев, транзакций, параметризованных запросов, ошибок, моделей и запросов; не привязан к SQLite.
- `go_gorm_sqlite_goose.md + go-gorm-sqlite-goose` — **условный** профиль для выбранной связки SQLite + GORM + Goose v3. Его выбор не происходит автоматически при активации Go/Huma/GORM.
- `go_observability.md + go-observability` — структурированные логи, корреляция, необязательные метрики и OpenTelemetry; размещение/экспорт телеметрии определяется проектом.
- `go_security.md + go-security` — применение проектной модели безопасности, проверка зависимостей и доказательных уязвимостей без навязывания внешних инфраструктурных мер.
- `go_http_client.md + go-http-client` — исходящие HTTP-клиенты стандартной библиотеки: соединения, контексты/таймауты, статусы, ограниченные ответы, опциональные обоснованные retries.

Рекомендации `go-core` разделяются на ошибки корректности/безопасности/совместимости и контекстно-зависимые предпочтения архитектуры/стиля. Для версии Go 1.27 учитывается поддержка generic methods конкретных типов, при этом в интерфейсах generic methods по-прежнему не разрешены. Старые материалы, включая некоторые разделы Go FAQ, не должны подменять release notes и спецификацию конкретной версии.

Контроль Go coverage описан в `go-testing/references/coverage-policy.md`. Новый целевой проект при включении `go-testing` задаёт в `CODEX_PROJECT.md` минимум 85% покрытых инструкций, полный пакетный scope, расположение профиля и команду проверки порога; исключения фиксируются решением владельца. Результаты покрытия и неисполненные проверки отражаются в отчётах агента, но сам репозиторий-шаблон не добавляет автоматически CI workflow для чужих проектов.

Профилирование применяется к доказанному или обоснованно подозреваемому росту памяти/ресурсов и к изменениям их жизненного цикла, а не механически к каждому исправлению. `go test -race` не обнаруживает утечки. Стабильный `goroutineleak`-профиль доступен с Go 1.27 и выявляет только часть блокировок; `/debug/pprof` требует защищённого диагностического доступа.

Go Core дополнительно содержит `service-lifecycle.md` (владение ресурсами, startup/shutdown, сигналы и health по выбору проекта), `performance-engineering.md` (профилирование, замеры, опциональный PGO) и `modules-and-build.md` (Go modules/workspaces/toolchain, сборка, CGO, build tags). Go Testing содержит `benchmark-regression.md` (повторяемость, оценка разброса и регрессии производительности). Никакие инструментальные зависимости не устанавливаются автоматически.

Языковой сервер Go описан в `go-core/references/gopls-language-server.md`: встроенный экспериментальный `gopls` MCP (detached или отдельно разрешённый attached), уже настроенный LSP или CLI `gopls check` могут предоставлять семантическую навигацию и диагностические замечания. При выборе в `CODEX_PROJECT.md` агент проверяет изменённые Go-файлы и затронутую область согласно закреплённым анализаторам и политике severity; для MCP `go_diagnostics` передаёт пути изменённых файлов для углублённого анализа. Проверка на окончательном состоянии исходников учитывается при приёмке, недоступная обязательная диагностика не считается успешной. Настройки, источники модулей и разрешения выбираются в целевом проекте; редактор, `gopls` и MCP не устанавливаются автоматически.

Интерактивная отладка Go в терминале описана в `go-core/references/runtime-debugging.md` и применяется только при необходимости и в пределах разрешённых побочных эффектов. Поддерживаются CLI `dlv debug`, `dlv test` и `dlv exec` с проверкой установленной версии Delve, совместимости Go и ввода в сохраняемую терминальную сессию. Отладчик не устанавливается автоматически, а при недоступном интерактивном вводе используются обычные тесты и логи. `deep_debugger` остаётся read-only и не запускает новые динамические эксперименты.

При использовании Goose **единственный источник истины для production-схемы — версионируемые миграции Goose**. `AutoMigrate` GORM не должен конкурировать с ними в startup, HTTP handlers или рабочих процессах. Для SQLite проверяются включение foreign keys на каждом соединении, busy timeout, опциональный WAL, транзакционные границы, конкуренция записи и миграции на заполненной БД. Важно учитывать, что обычный GORM SQLite-драйвер использует CGO, а актуальная документация CLI Goose описывает иной SQLite-драйвер; совместимость и доступные функции должны проверяться на конкретных версиях.

Для `go-observability` и `go-security` роль приложения, доверенные акторы, принятые риски, допустимость полного логирования токенов/пакетов и разрешённые получатели задаются **один раз** в общем разделе `Go Application Context And Data Disclosure Policy` файла `CODEX_PROJECT.md`. Агент применяет выбранную политику без пересмотра при каждой задаче. `full` допускает точные значения выбранных полей в логах самого приложения; передача этих данных в GitHub, агентские ответы или внешние экспортёры требует отдельной политики. Противоречие фактическому развёртыванию должно быть предъявлено владельцу, а не исправляться молча.

Чтобы использовать этот набор в целевом проекте, перечислите выбранные идентификаторы в `Active Stack Profiles`, точные пары в `Active Rules` и `Active Skills`, заполните соответствующие Go-профили из `.codex/project.template.md` и скопируйте `.codex/rules/material_dependencies.md` для проверки зависимостей. Неизвестные версии Go, Huma, GORM, SQLite и Goose нельзя подставлять по умолчанию. Отсутствие выбранного ORM не препятствует использованию Go или Huma.

Официальные источники: [Go](https://go.dev/doc/), [Go security](https://go.dev/doc/security/), [OpenTelemetry Go](https://opentelemetry.io/docs/languages/go/), [Go net/http](https://pkg.go.dev/net/http), [Huma](https://huma.rocks/), [GORM](https://gorm.io/docs/), [Goose](https://pressly.github.io/goose/), [SQLite](https://www.sqlite.org/docs.html).


### Кэширование Go: Otter v2 и NATS JetStream KV

Кэширование в Go представлено двумя независимыми профилями:

- `go_local_cache.md + go-local-cache` — локальный кэш только одного процесса на `github.com/maypok86/otter/v2`: `MaximumSize` или `MaximumWeight`, TTL, загрузка, опциональный refresh, память, владельцы ресурсов и `StopAllGoroutines`. Текущий upstream модуль требует Go 1.24+; фактическое требование определяется зафиксированной версией.
- `go_nats_kv_cache.md + go-nats-kv-cache` — распределённый кэш напрямую на `github.com/nats-io/nats.go/jetstream`: bucket ownership и ограничения, `Get/Put/Create/Update/Delete`, ревизии, TTL bucket, контролируемые watchers, отказоустойчивость и реальные тесты на изолированном JetStream. Требование Go зависит от закреплённой версии `nats.go` (актуальная основная ветка использует Go 1.26+).

Оба скилла требуют активный `go-core`. Применение `go-testing`, `go-huma-v2` и `go-gorm` зависит от конкретной задачи. Общие принципы ключей/версий/TTL/инвалидации хранятся в `go-core/references/cache-design.md`, без копирования API двух библиотек.

Данные кэша должны быть восстановимы из источника истины. Локальный Otter не синхронизирует записи между процессами; NATS KV не гарантирует строгий read-your-writes во всех топологиях. Автоматического объединения Otter + NATS в L1/L2 **нет**: оно потребует отдельного согласованного решения. В `CODEX_PROJECT.md` выбирается только нужный режим и конкретные настройки; сетевые bucket не создаются/не изменяются в рамках изменений документации или кода без отдельной авторизации.

Официальные источники: [Otter v2](https://github.com/maypok86/otter), [NATS Go](https://github.com/nats-io/nats.go), [JetStream KV](https://docs.nats.io/nats-concepts/jetstream/key-value-store).

## Проектирование интерфейсов по Apple HIG

`apple-hig-design` — framework-neutral навык для проектирования интерфейсов, визуальной иерархии, композиции, геометрии, типографики, цвета, взаимодействий, доступности и анимации. `apple_design.md` фиксирует обязательные ограничения при выборе правила. Для веб- и Android-проектов HIG служит источником переносимых принципов, а не спецификацией CSS/Android или требованием копировать внешний вид Apple. Для `android-ui-ux` это явно объявленная hard dependency только на skill.

- Навык активируется точной записью `apple-hig-design` в `Active Skills` файла `CODEX_PROJECT.md`; правило — отдельной записью `apple_design.md` в `Active Rules`.
- Правило имеет одностороннюю hard dependency от `apple-hig-design`: при его выборе оба материала должны быть независимо активны, а `.codex/rules/material_dependencies.md` присутствовать в целевом проекте. Навык может использоваться без правила. Неявной активации по frontend-стеку, наличию файлов или упоминанию HIG нет.
- Утверждённая дизайн-система, требования пользователя и применимые требования доступности сохраняют приоритет; конфликты требуют явного разрешения. Нативные метрики, Liquid Glass, SF Symbols, шрифты и другие ресурсы Apple не переносятся в Web или Android автоматически. Сохраняется необходимая плотность данных профессиональных интерфейсов.
- `ui_ux_validation.md + ui-ux-review` сохраняют взаимную hard dependency: обе записи должны быть независимо активны с `material_dependencies.md`. Общие критерии применяются к фактической поверхности; Playwright, CSS/CSS animation, Tailwind, SCSS и Vue SVG остаются отдельными web-ориентированными материалами. Новых библиотек или MCP-серверов не требуется.
- В `.agents/skills/apple-hig-design/references/` находятся тематические рекомендации, индекс 158 тем HIG, 26 сессий WWDC и 44 статей Apple Design из исходного архива с базовой датой 25.10.2026. Это карта источников, а не подтверждение их текущей доступности или копия документации Apple. Точные метрики, версии и спорные рекомендации проверяются по актуальному первоисточнику.

Основные источники: [Apple HIG](https://developer.apple.com/design/human-interface-guidelines/), [Apple Design](https://developer.apple.com/design/), [WCAG 2.2](https://www.w3.org/TR/WCAG22/), [WAI-ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/).

## Профиль Vue SVG graphics

Пакет `vue_svg_graphics.md + vue-svg-graphics-expert` предназначен для переиспользуемой параметризуемой SVG-графики, которую Vue 3 формирует или изменяет на уровне geometry, paint, semantics либо motion.

- профиль требует активный `vue3-typescript-vite` и exact Vue SVG rule/skill pair;
- статичная графика без внутренней параметризации остаётся Vite-managed asset, а inline SVG используется только при необходимости реактивной геометрии, внутренних токенов, definitions, анимации или semantics;
- профиль фиксирует назначение SVG, rendering mode, browser targets, SSR и ID strategy, geometry source, `viewBox`/aspect-ratio policy, color token source, accessibility classification, motion, optimization и validation matrix;
- gradients, masks, clip paths, filters, markers, titles и descriptions используют уникальные детерминированные IDs, совместимые с несколькими экземплярами и SSR/hydration;
- untrusted SVG не вставляется через `v-html`;
- visual references преобразуются в переносимые решения по композиции, слоям, negative space, silhouette language, lighting и semantic color roles, а не копируются как конкретные защищённые assets;
- CSS, CSS animation, Tailwind CSS, UI/UX validation и тестирование подключаются только как отдельные активные overlays;
- Vite target, CSS target, Tailwind compatibility и native SVG/browser behavior проверяются как разные границы совместимости.

Архитектура компонентов, browser/accessibility/motion, art direction/color, good/bad patterns и официальные источники находятся в `.agents/skills/vue-svg-graphics-expert/references/`.

## Профиль Jira Data Center

Пакет `jira_data_center.md + jira-data-center` version-locked к Jira Data Center / Jira Software `8.22.x`.

- отдельный rule или skill выбирается через точный `Active Rules` или `Active Skills`, а весь пакет также может быть выбран через `jira-data-center` stack profile или включённый специализированный Jira section;
- применение пакета дополнительно требует включённый и полный специализированный Jira section с exact rule/skill pair и `8.22.x` либо точной `8.22.z` версией;
- runtime version проверяется через `/rest/api/2/serverInfo`;
- упоминание Jira в задаче само по себе не активирует пакет;
- runtime вне `8.22.x` останавливает применение пакета после version diagnostic;
- другая major/minor версия требует отдельного проверенного profile/rule/skill package либо явного обновления version boundary этого пакета.

## Правила работы с Obsidian-материалами

Obsidian-related rules и skills требуют MCP-only подхода:

- операции чтения, поиска, создания, обновления, перемещения, архивирования и проверки Obsidian vault выполняются через Semantic Notes Vault MCP;
- `raw/`, `wiki/`, `tasks/` и `archive/` считаются логическими путями vault, а не путями файловой системы репозитория;
- запрещено обходить MCP через shell-команды, скрипты, прямое чтение файлов, editor search или Git-операции по vault-содержимому;
- перед изменением существующей заметки её нужно прочитать через MCP, изменить минимально безопасной операцией и затем перечитать для проверки результата;
- whole-note replacement допустим только для явно запрошенной полной замены или осознанной регенерации заметки;
- `obsidian-mcp-core` определяет безопасный доступ, а `obsidian-llm-wiki` и `obsidian-taskbook` активируются как независимые overlays.

## Принципы ведения материалов

При добавлении новых rules и skills соблюдайте следующие принципы:

1. **Переносимость** — материал не должен зависеть от внутренней структуры одного конкретного проекта, если это не указано явно.
2. **Ясная область применения** — должно быть понятно, для какого агента, языка, framework, external system и сценария предназначен материал.
3. **Явные внешние зависимости** — требования к приложениям, плагинам, MCP-серверам, языкам, frameworks и библиотекам описываются рядом с rule или skill.
4. **Явные зависимости между материалами** — зависимый entrypoint содержит точные имена обязательных skills и пути обязательных rules; подробная методика проверки хранится в `material_dependencies.md`.
5. **Разделение dependency types** — hard dependencies и optional coordination должны быть разнесены по отдельным разделам и не использовать одинаковую безусловную формулировку. Runtime/tool requirements (например, Editor, CLI, SDK, package или module version) не считаются material dependencies и проверяются owning profile отдельно.
6. **Минимум неявных предположений** — источник истины для конкретного проекта — его `CODEX_PROJECT.md` и repository metadata.
7. **Актуальность** — устаревшие rules, skills и references следует обновлять или удалять.
8. **Краткий routing description** — поле `description` в frontmatter кратко формулирует условия активации и отличительные ключевые слова. Полный перечень возможностей, workflow и ограничений остаётся в теле `SKILL.md`.
9. **README как справочник** — README описывает актуальный состав, назначение, активацию и ограничения материалов. Изменения структуры, путей и зависимостей отражаются в README в том же PR; история доработок и принятых промежуточных решений остаётся в PR или релизах.

## Версионирование

Репозиторий использует [Semantic Versioning](https://semver.org/) и Git tags вида `vX.Y.Z` как источник истины для версии. Базовая версия схемы — `v1.1.0`.

Каждый pull request в `master` должен иметь ровно один version label:

- `version:patch` — обратно совместимое исправление существующего rule, skill, profile или документации, влияющей на их корректное использование;
- `version:minor` — новый rule, skill, profile или обратно совместимое расширение существующего контракта;
- `version:major` — несовместимое изменение структуры, activation contract, имени или доступности существующего rule/skill/profile;
- `version:none` — изменения инфраструктуры или обслуживания репозитория, которые не меняют распространяемый контракт материалов.

Workflow `.github/workflows/version-label.yml` проверяет наличие допустимого единственного version label. Check `Validate version label` должен быть обязательным для merge в защищённую ветку `master`.

После merge PR workflow `.github/workflows/versioning.yml` создаёт следующий Git tag через `GregoryGost/version-tagger`. Текущая версия берётся из последнего Git tag; fallback `1.1.0` передаётся явно, так как репозиторий не содержит `package.json`. Для `version:none` новый tag не создаётся.

GitHub Releases автоматически не создаются: версией репозитория является Git tag.

## Участие в разработке

Для изменения репозитория:

1. создайте ветку от актуальной `master`;
2. добавьте или обновите rules, skills либо documentation;
3. проверьте согласованность README, `AGENTS.md`, project template, rules, skills и их явных зависимостей;
4. явно опишите изменения внешних зависимостей;
5. откройте pull request с кратким описанием назначения изменений.

Прямые изменения `master` не используются.

## Лицензия

Проект распространяется по лицензии MIT. См. файл `LICENSE`.
