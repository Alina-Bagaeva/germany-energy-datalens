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

const title = {
    text: `Солнцу и ветру до 2030 года не хватает ${num(gap)} ГВт`,
};

// Цель рисуется широкой полосой на фоне; факт — более узкой поверх неё.
const seriesSpecs = [
    {
        source: targetSeries,
        name: 'Цель 2030',
        color: '#D98E04',
        barMaxWidth: 80,
    },
    {
        source: factSeries,
        name: 'Факт 2025',
        color: '#0B2545',
        barMaxWidth: 24,
    },
];

module.exports = {
    chart: {
        margin: {left: 10, right: 10, top: 10, bottom: 10},
    },
    title,
    legend: {
        enabled: true,
        position: 'bottom',
        align: 'left',
        justifyContent: 'start',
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
            categories: xCategories,
            order: 'reverse',
            lineVisible: false,
            grid: {enabled: false},
        },
    ],
};
