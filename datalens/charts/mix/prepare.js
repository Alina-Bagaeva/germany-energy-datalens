const Dataset = require('libs/dataset/v2');

const rows = Dataset.getDatasetRows({datasetName: 'energy'})
    .filter((row) => row.chart === 'mix');

const seriesOrder = [
    'Бурый уголь',
    'Каменный уголь',
    'Природный газ',
    'Атомная энергия',
    'ВИЭ',
    'Прочие',
];

const colors = {
    'Бурый уголь': '#8C5A3C',
    'Каменный уголь': '#4C5660',
    'Природный газ': '#DE8B2D',
    'Атомная энергия': '#8B6BB1',
    'ВИЭ': '#1B7F79',
    'Прочие': '#C2CBD4',
};

const orderByX = new Map(rows.map((row) => [row.x, Number(row.x_order)]));
const xCategories = [...new Set(rows.map((row) => row.x))]
    .sort((left, right) => orderByX.get(left) - orderByX.get(right));

const seriesNames = seriesOrder.filter((name) =>
    rows.some((row) => row.series === name)
);

const latestYear = xCategories[xCategories.length - 1];
const latestRows = rows.filter((row) => row.x === latestYear);
const latestTotal = latestRows.reduce((sum, row) => sum + Number(row.value), 0);
const latestRenewables = Number(
    latestRows.find((row) => row.series === 'ВИЭ')?.value || 0
);
const latestShare = latestTotal ? (latestRenewables / latestTotal) * 100 : 0;

const num = (value, digits = 1) => {
    const factor = 10 ** digits;
    const rounded = Math.round(value * factor) / factor;
    return rounded.toFixed(digits).replace('.', ',').replace(/,0+$/, '');
};

const title = {
    text: `ВИЭ — ${num(latestShare)}% валовой генерации в ${latestYear} году`,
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
        data: seriesNames.map((seriesName) => ({
            type: 'bar-x',
            name: seriesName,
            color: colors[seriesName],
            stacking: 'percent',
            dataLabels: {enabled: false},
            data: xCategories.map((x, index) => {
                const row = rows.find((candidate) =>
                    candidate.series === seriesName && candidate.x === x
                );

                if (!row) {
                    return null;
                }

                const point = {x: index, y: Number(row.value)};

                if (seriesName === 'ВИЭ' && x === latestYear) {
                    point.label = `${num(latestShare)}%`;
                    point.dataLabels = {enabled: true};
                }

                return point;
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
        },
    ],
};
