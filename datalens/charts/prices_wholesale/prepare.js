const Dataset = require('libs/dataset/v2');

const rows = Dataset.getDatasetRows({datasetName: 'energy'})
    .filter((row) => row.chart === 'prices_wholesale');

const orderByX = new Map(rows.map((row) => [row.x, Number(row.x_order)]));
const xCategories = [...new Set(rows.map((row) => row.x))]
    .sort((left, right) => orderByX.get(left) - orderByX.get(right));

const num = (value, digits = 1) => {
    const factor = 10 ** digits;
    const rounded = Math.round(value * factor) / factor;
    return rounded.toFixed(digits).replace('.', ',').replace(/,0+$/, '');
};

const valueFor = (x) => {
    const row = rows.find((candidate) => candidate.series === 'Оптовый рынок' && candidate.x === x);
    return row ? Number(row.value) : null;
};

const latestActualX = xCategories[xCategories.length - 2];
const forecastX = xCategories[xCategories.length - 1];
const latestActual = valueFor(latestActualX);

const actualData = xCategories
    .slice(0, -1)
    .map((x, index) => {
        const value = valueFor(x);
        if (value === null) {
            return null;
        }

        const point = {x: index, y: value, label: num(value)};
        if (x === xCategories[0] || x === latestActualX) {
            point.dataLabels = {enabled: true};
        }
        return point;
    })
    .filter(Boolean);

const forecastValue = valueFor(forecastX);
const forecastData = [
    {
        x: xCategories.length - 2,
        y: latestActual,
        label: '',
        tooltip: {enabled: false},
        dataLabels: {enabled: false},
    },
    forecastValue === null
        ? null
        : {
              x: xCategories.length - 1,
              y: forecastValue,
              label: num(forecastValue),
              dataLabels: {enabled: true},
          },
].filter(Boolean);

const title = {
    text: `Оптовые цены — ${num(latestActual)} €/МВт·ч в ${latestActualX}`,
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
        data: [
            {
                type: 'line',
                name: 'Факт',
                color: '#0B2545',
                dataLabels: {enabled: true},
                data: actualData,
            },
            {
                type: 'line',
                name: '2027 (форвард)',
                color: '#D98E04',
                dashStyle: 'Dash',
                dataLabels: {enabled: true},
                data: forecastData,
            },
        ],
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
        },
    ],
};
