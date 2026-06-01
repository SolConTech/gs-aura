window.AuraDashboard = window.AuraDashboard || {};

(function(dashboard) {
    const SVG_NS = 'http://www.w3.org/2000/svg';

    function svgEl(name, attrs) {
        const el = document.createElementNS(SVG_NS, name);
        if (attrs) {
            Object.keys(attrs).forEach(function(key) {
                el.setAttribute(key, attrs[key]);
            });
        }
        return el;
    }

    function buildAreaPath(points, baseY) {
        if (!points.length) return '';
        let d = 'M ' + points[0].x + ' ' + baseY;
        d += ' L ' + points.map(function(point) {
            return point.x + ' ' + point.y;
        }).join(' L ');
        d += ' L ' + points[points.length - 1].x + ' ' + baseY + ' Z';
        return d;
    }

    function buildLinePath(points) {
        if (!points.length) return '';
        return 'M ' + points.map(function(point) {
            return point.x + ' ' + point.y;
        }).join(' L ');
    }

    function renderLineChart(container, options) {
        const width = 600;
        const height = 240;
        const padL = 40;
        const padR = 10;
        const padT = 16;
        const padB = 28;
        const innerW = width - padL - padR;
        const innerH = height - padT - padB;
        const svg = svgEl('svg', { viewBox: '0 0 ' + width + ' ' + height, preserveAspectRatio: 'none' });

        const defs = svgEl('defs');
        ['blue', 'yellow'].forEach(function(color) {
            const grad = svgEl('linearGradient', {
                id: 'chart-area-' + color,
                x1: '0',
                y1: '0',
                x2: '0',
                y2: '1'
            });
            const stops = color === 'blue'
                ? [['0%', '#60a5fa', '0.35'], ['100%', '#60a5fa', '0']]
                : [['0%', '#facc15', '0.25'], ['100%', '#facc15', '0']];

            stops.forEach(function(stop) {
                grad.appendChild(svgEl('stop', {
                    offset: stop[0],
                    'stop-color': stop[1],
                    'stop-opacity': stop[2]
                }));
            });
            defs.appendChild(grad);
        });
        svg.appendChild(defs);

        const yMin = options.yMin;
        const yMax = options.yMax;

        options.yTicks.forEach(function(tick) {
            const y = padT + innerH - ((tick - yMin) / (yMax - yMin)) * innerH;
            svg.appendChild(svgEl('line', {
                x1: padL,
                y1: y,
                x2: width - padR,
                y2: y,
                class: 'chart-grid-line'
            }));

            const label = svgEl('text', {
                x: padL - 8,
                y: y + 3,
                class: 'chart-axis-label',
                'text-anchor': 'end'
            });
            label.textContent = tick;
            svg.appendChild(label);
        });

        options.xLabels.forEach(function(labelText, index) {
            const x = padL + (index / (options.xLabels.length - 1)) * innerW;
            const label = svgEl('text', {
                x,
                y: height - 8,
                class: 'chart-axis-label',
                'text-anchor': 'middle'
            });
            label.textContent = labelText;
            svg.appendChild(label);
        });

        function mapSeries(values) {
            return values.map(function(value, index) {
                return {
                    x: padL + (index / (values.length - 1)) * innerW,
                    y: padT + innerH - ((value - yMin) / (yMax - yMin)) * innerH,
                    v: value
                };
            });
        }

        options.series.forEach(function(serie) {
            const points = mapSeries(serie.values);
            if (serie.area) {
                svg.appendChild(svgEl('path', {
                    d: buildAreaPath(points, padT + innerH),
                    class: 'chart-area-' + serie.color
                }));
            }
            svg.appendChild(svgEl('path', {
                d: buildLinePath(points),
                class: 'chart-line chart-line-' + serie.color
            }));
        });

        if (options.tooltip) {
            const tooltip = options.tooltip;
            const primaryPoints = mapSeries(options.series[0].values);
            const index = Math.min(primaryPoints.length - 1, Math.max(0, tooltip.index));
            const point = primaryPoints[index];

            svg.appendChild(svgEl('line', {
                x1: point.x,
                y1: padT,
                x2: point.x,
                y2: padT + innerH,
                class: 'chart-cursor-line'
            }));

            const boxW = 156;
            const boxH = 50;
            let boxX = point.x - boxW - 12;
            if (boxX < padL) boxX = point.x + 12;
            const boxY = Math.max(padT, point.y - boxH / 2);

            svg.appendChild(svgEl('rect', {
                x: boxX,
                y: boxY,
                width: boxW,
                height: boxH,
                rx: 6,
                ry: 6,
                class: 'chart-tooltip'
            }));

            const time = svgEl('text', { x: boxX + 14, y: boxY + 20, class: 'chart-tooltip-time' });
            time.textContent = tooltip.time;
            svg.appendChild(time);

            const value = svgEl('text', { x: boxX + 14, y: boxY + 38, class: 'chart-tooltip-value' });
            value.textContent = tooltip.label + ' : ' + tooltip.value;
            svg.appendChild(value);

            svg.appendChild(svgEl('circle', {
                cx: point.x,
                cy: point.y,
                r: 5,
                class: 'chart-cursor-dot'
            }));
        }

        container.innerHTML = '';
        container.appendChild(svg);
    }

    dashboard.charts = {
        renderLineChart
    };
})(window.AuraDashboard);
