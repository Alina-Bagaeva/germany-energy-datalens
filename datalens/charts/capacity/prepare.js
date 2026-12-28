const Dataset = require('libs/dataset/v2');

const rows = Dataset.getDatasetRows({datasetName: 'energy'})
    .filter((row) => row.chart === 'capacity');

const factSeries = '2025 (факт)';
const targetSeries = '2030 (цель)';

const orderByX = new Map(rows.map((row) => [row.x, Number(row.x_order)]));
const xCategories = [...new Set(rows.map((row) => row.x))]
    .sort((left, right) => orderByX.get(left) - orderByX.get(right));

const totalFor = (seriesName) =>
    rows
        .filter((row) => row.series === seriesName)
        .reduce((sum, row) => sum + Number(row.value), 0);

const actualTotal = totalFor(factSeries);
const targetTotal = totalFor(targetSeries);
const gap = targetTotal - actualTotal;

const num = (value, digits = 1) => {
    const factor = 10 ** digits;
    const rounded = Math.round(value * factor) / factor;
    return rounded.toFixed(digits).replace('.', ',').replace(/,0+$/, '');
};

// В Gravity заголовок чарта центрируется, поэтому заголовок показан
// как title легенды в верхнем левом углу.
const headline = `Солнцу и ветру до 2030 года не хватает ${num(gap)} ГВт`;

// SVG-подписи категорий Gravity выравнивает по правому краю. Дополняем
// короткую подпись неразрывными пробелами, чтобы колонка визуально шла слева.
// При смене шрифта или текста подписей количество пробелов может измениться.
const yLabels = xCategories.map((category) => {
    if (category === 'Солнце') {
        return `${category}\u00A0\u00A0\u00A0\u00A0\u00A0\u00A0\u00A0\u00A0\u00A0\u00A0\u00A0\u00A0\u00A0\u00A0\u00A0`;
    }
    return category;
});

// Цель рисуется широкой полосой на фоне; факт — более узкой поверх неё.
// Шрифты используют токены Gravity UI и переключаются вместе с темой.
// Факт — непрозрачный стандартный серый токен Gravity UI. Обычные
// base-neutral токены полупрозрачные: поверх янтарной цели они дают
// бежевый оттенок, поэтому выбран непрозрачный серый токен.
const seriesSpecs = [
    {
        source: targetSeries,
        name: 'Цель 2030, ГВт',
        color: '#f3b65aff',
        barMaxWidth: 24,
        borderRadius: 4,
    },
    {
        source: factSeries,
        name: 'Факт 2025, ГВт',
        color: 'var(--g-color-base-float-medium)',
        barMaxWidth: 16,
        borderRadius: 4,
    },
];

module.exports = {
    chart: {
        margin: {left: 10, right: 10, top: 10, bottom: 10},
    },
    legend: {
        enabled: true,
        position: 'top',
        // justifyContent: 'center' нужен, чтобы align: 'left' сработал.
        align: 'left',
        justifyContent: 'center',
        title: {
            text: headline,
            align: 'left',
            style: {fontColor: 'var(--g-color-text-primary)', fontSize: '15px', fontWeight: 600},
        },
    },
    series: {
        data: seriesSpecs
            .filter((spec) => rows.some((row) => row.series === spec.source))
            .map((spec) => ({
                type: 'bar-y',
                name: spec.name,
                color: spec.color,
                grouping: false,
                barMaxWidth: spec.barMaxWidth,
                borderRadius: spec.borderRadius,
                dataLabels: {enabled: true},
                data: xCategories.map((x, index) => {
                    const row = rows.find((candidate) =>
                        candidate.series === spec.source && candidate.x === x
                    );

                    return row
                        ? {
                              x: Number(row.value),
                              y: index,
                              label: num(Number(row.value)),
                          }
                        : null;
                }).filter(Boolean),
            })),
    },
    xAxis: {
        min: 0,
        lineVisible: false,
        grid: {enabled: false},
        labels: {enabled: false},
    },
    yAxis: [
        {
            type: 'category',
            categories: yLabels,
            order: 'reverse',
            lineVisible: false,
            grid: {enabled: false},
            labels: {
                maxWidth: 160,
                style: {fontColor: 'var(--g-color-text-primary)', fontSize: '14px', fontWeight: 600},
            },
        },
    ],
};
