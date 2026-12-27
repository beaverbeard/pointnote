# Встроенный Слопоскоп · Embedded Sloposkop

PointNote включает [рабочие модули Слопоскопа](../references/sloposkop/guide.md) и [сценарий их применения](../references/visual-review.md). Запуск на презентации не требует сети. Обновляется репозиторий и установочный архив. Для обновления своей установки скачайте свежий `pointnote.zip` из [Releases](https://github.com/beaverbeard/pointnote/releases) и замените папку скилла. Сохраните собственные правки отдельно.

[GitHub Actions](https://github.com/beaverbeard/pointnote/actions/workflows/sloposkop.yml) сверяет основную ветку [beaverbeard/sloposkop](https://github.com/beaverbeard/sloposkop) каждые шесть часов и по команде Run workflow. Запуски по расписанию могут задерживаться. При изменении встроенной части проверяется архив и выпускается очередная предварительная версия PointNote. Изменения витрины и обложек не вызывают выпуск. Старые архивы остаются на месте.

PointNote ships with the whole visual review runtime. It works offline. A scheduled check every six hours and manual workflow runs bring updates from Sloposkop main into new PointNote pre-releases. Replace the installed PointNote folder with the newest ZIP from Releases. Keep a separate copy of any local customizations.

## Сборка для разработчиков

```sh
python3 tools/sloposkop.py sync
python3 tools/sloposkop.py build
python3 tools/smoke.py dist/pointnote.zip
node --check references/sloposkop/scripts/probe.js
```

- `sync` запрашивает Git только при обновлении. Для локальной проверки доступен `--source /path/to/sloposkop`, для воспроизведения — `--revision <commit>`. Исходник — `.claude/skills/sloposkop/` и MIT-лицензия. Файл SKILL.md преобразуется в guide.md без блока регистрации, метаданные отдельного агента пропускаются. Справочники, индекс и программы переносятся целиком.
- [Манифест](../references/sloposkop/source.json) хранит исходный коммит последнего изменения содержимого и SHA-256 файлов. Меняйте общие правила в Слопоскопе, а сценарий для слайдов в PointNote. Смена лицензии, потеря файлов, несовпадение индексов или ручное изменение копии останавливают синхронизацию до разбора. Сверяйте результат в Actions.
- `build` работает локально, сверяет содержимое, формирует `dist/pointnote.zip` и `dist/SHA256SUMS`. Для установки нужен только ZIP. В него попадают одна точка входа, лицензии, иллюстрации и справочники со встроенными инструментами.
- Автотест распаковывает ZIP и проверяет поиск по каждому правилу, пары с изменениями и контрольные пары без изменений. Это проверка программ. Решения агента и восприятие зрителями требуют отдельной оценки.
- В Actions импортированные программы тестируются в задании с правом чтения. Задание публикации заново собирает архив из проверенного коммита, сверяет контрольную сумму и не запускает импортированные программы. При прерывании после отправки коммита повторите Run workflow. Перед публикацией проверяется, что основная ветка не ушла вперёд.
