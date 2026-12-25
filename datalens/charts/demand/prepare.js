const Dataset = require('libs/dataset/v2');

const rows = Dataset.getDatasetRows({datasetName: 'energy'})
    .filter((row) => row.chart === 'demand');

const seriesOrder = ['Факт 2025', 'Нижняя оценка', 'Верхняя оценка'];

const colors = {
    'Факт 2025': '#0B2545',
    'Нижняя оценка': '#E8B25C',
    'Верхняя оценка': '#D98E04',
};

const orderByX = new Map(rows.map((row) => [row.x, Number(row.x_order)]));
const xCategories = [...new Set(rows.map((row) => row.x))]
    .sort((left, right) => orderByX.get(left) - orderByX.get(right));

const num = (value, digits = 1) => {
    const factor = 10 ** digits;
    const rounded = Math.round(value * factor) / factor;
    return rounded.toFixed(digits).replace('.', ',').replace(/,0+$/, '');
};

const upper2045 = rows.find(
    (row) => row.series === 'Верхняя оценка' && row.x === '2045'
);

const title = {
    text: upper2045
        ? `К 2045 году спрос — до ${num(Number(upper2045.value))} ТВт·ч`
        : 'Спрос на электроэнергию: факт и сценарии',
};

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
        data: seriesOrder
            .filter((name) => rows.some((row) => row.series === name))
            .map((seriesName) => ({
                type: 'bar-x',
                name: seriesName,
                color: colors[seriesName],
                dataLabels: {enabled: true},
                data: xCategories.map((x, index) => {
                    const row = rows.find((candidate) =>
                        candidate.series === seriesName && candidate.x === x
                    );

                    return row
                        ? {x: index, y: Number(row.value), label: num(Number(row.value))}
                        : null;
                }).filter(Boolean),
            })),
    },
    xAxis: {
        type: 'category',
        categories: xCategories,
        lineVisible: false,
        grid: {enabled: false},
    },
    yAxis: [
        {
            lineVisible: false,
            grid: {enabled: false},
            labels: {enabled: false},
        },
    ],
};
