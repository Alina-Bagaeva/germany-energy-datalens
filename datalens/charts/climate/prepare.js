const Dataset = require('libs/dataset/v2');

const allRows = Dataset.getDatasetRows({datasetName: 'energy'})
    .filter((row) => row.chart === 'climate');

const baselineRow = allRows.find((row) => row.x === '1990');

const rows = allRows.filter((row) => row.x !== '1990');

const orderByX = new Map(rows.map((row) => [row.x, Number(row.x_order)]));
const xCategories = [...new Set(rows.map((row) => row.x))]
    .sort((left, right) => orderByX.get(left) - orderByX.get(right));

const num = (value, digits = 1) => {
    const factor = 10 ** digits;
    const rounded = Math.round(value * factor) / factor;
    return rounded.toFixed(digits).replace('.', ',').replace(/,0+$/, '');
};

const actualX = xCategories[0];

const specs = [
    {
        name: `Факт ${actualX}`,
        color: '#0B2545',
        data: rows
            .filter((row) => row.series === 'Факт / цель' && row.x === actualX),
    },
    {
        name: 'Цель',
        color: '#D98E04',
        data: rows
            .filter((row) => row.series === 'Факт / цель' && row.x !== actualX),
    },
    {
        name: 'Прогноз',
        color: '#E8B25C',
        data: rows.filter((row) => row.series === 'Прогноз (данные 2026)'),
    },
].filter((spec) => spec.data.length > 0);

const forecast2045 = rows.find(
    (row) => row.series === 'Прогноз (данные 2026)' && row.x === '2045'
);
const baseline = baselineRow ? Number(baselineRow.value) : null;

const titleText = forecast2045
    ? `К 2045 году — ${num(Number(forecast2045.value))} млн т вместо нуля` +
      (baseline === null ? '' : ` (1990: ${num(baseline)})`)
    : 'Выбросы: факт, цели и прогноз до 2045 года';

module.exports = {
    chart: {
        margin: {left: 10, right: 10, top: 10, bottom: 10},
    },
    title: {text: titleText},
    legend: {
        enabled: true,
        position: 'bottom',
        align: 'left',
        justifyContent: 'start',
    },
    series: {
        data: specs.map((spec) => ({
            type: 'bar-x',
            name: spec.name,
            color: spec.color,
            dataLabels: {enabled: true},
            data: xCategories.map((x, index) => {
                const row = spec.data.find((candidate) => candidate.x === x);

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
