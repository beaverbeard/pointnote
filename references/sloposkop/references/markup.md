# Разбор на макете / Visual notes

Для быстрого согласования и пересылки сделай PNG с короткой подписью под макетом. Для внесения правок сделай интерактивный HTML. Если нужны оба, собери их из одного списка замечаний. В Detect не меняй оригинал. Для PNG или JPEG расположение каждой рамки задай по открытому изображению. Для документа сначала получи разрешённый рендер нужной страницы. Не используй один кадр как доказательство поведения сайта или движения.

`python3 scripts/mark.py input.png notes.json review.html`

Use an existing PNG or JPEG, a JSON array and a new HTML or PNG path. Add `--lang en` for English. Coordinates are percentages from the displayed top left, in the order x, y, width, height. Example values below are illustrative. Pick accurate locations on the actual rendering. Select issue, keep or question. Verify the page and the placement of markers. Keep the original unchanged.

```json
[{"box":[12,30,40,9],"kind":"issue","title":"Подпись уехала","why":"Цена синего набора оказалась у красного. Переставить только подпись.","keep":"Порядок товаров и суммы.","test":"Сверить названия и цены с прайсом на телефоне."}]
```

От одной до двенадцати меток на листе. Одна метка на одну причину. Если всё хорошо, отметь, что сохранить, только когда это полезно. После сборки проверь совпадение рамки и цели, читаемость номера и переход к замечанию. На узком экране проверь, что метки не перекрывают друг друга. В исходнике ничего менять не требуется. Страница содержит полную копию изображения, включая возможные метаданные. Храни её с теми же ограничениями доступа.


## Точное положение / Placement

Для нескольких областей с общей причиной добавь к одной записи `"also":[[54,22,10,5]]`. Все рамки ведут к одному замечанию. Номер стоит у основной рамки. Если номер закрыл текст, выбери свободную сторону через `"anchor":"right"`. Допустимы auto, top, bottom, left, right, inside. Всегда открой результат в браузере. При узкой полосе сверху или снизу выбери сторону с достаточным зазором. Скрытие меток должно показывать исходное изображение без изменений.

Use the optional also array for additional rectangles belonging to one finding. All coordinates use the same percentages. Move the number to a clear side with anchor. Check the rendered result at the intended size. Use PNG for a short shareable note or HTML to work through the changes. Use both if requested. Do not overwrite the source.

## Для пересылки / Short version

`python3 scripts/mark.py input.png notes.json review.png`

Оставь одно главное замечание или несколько коротких. В поле `short` напиши, что изменить и что оставить. Без него под заголовком появится `why`. Проверь читаемость картинки целиком. Подробные поля `keep` и `test` видны в HTML. Для PNG нужны локальные Playwright для Python и Chromium. При необходимости укажи путь к установленному браузеру в `CHROME`. Если они недоступны, отдай HTML и укажи ограничение. Не загружай оригинал на внешние сервисы.

PNG uses local Python Playwright and Chromium (optional executable path in `CHROME`). Keep the caption short. Supply `short` for the action and what to preserve, otherwise the image includes `why`. HTML includes all review details and requires only the Python standard library. If PNG is unavailable, state the limitation and provide HTML. Keep the original local.
