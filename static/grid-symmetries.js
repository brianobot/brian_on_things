/* The grid-symmetries figure (templates/components/symmetries.html): draws the grid as SVG and
   animates it through the 8 symmetries of the square. */
(function () {
	var NS = 'http://www.w3.org/2000/svg'
	var T = [
		function (x, y) { return [x, y] },
		function (x, y) { return [-y, x] },
		function (x, y) { return [-x, -y] },
		function (x, y) { return [y, -x] },
		function (x, y) { return [-x, y] },
		function (x, y) { return [x, -y] },
		function (x, y) { return [y, x] },
		function (x, y) { return [-y, -x] },
	]
	var FORMULA = ['(x, y)', '(−y, x)', '(−x, −y)', '(y, −x)', '(−x, y)', '(x, −y)', '(y, x)', '(−y, −x)']
	var R = 3, CELL = 60, PAD = 34, SIZE = 2 * R * CELL + 2 * PAD
	var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches

	function el(name, attrs, parent) {
		var e = document.createElementNS(NS, name)
		for (var k in attrs) e.setAttribute(k, attrs[k])
		if (parent) parent.appendChild(e)
		return e
	}
	var sx = function (x) { return PAD + (x + R) * CELL }
	var sy = function (y) { return PAD + (R - y) * CELL }
	var fmt = function (p) { return '(' + p.map(function (v) { return v < 0 ? '−' + -v : '' + v }).join(', ') + ')' }

	function setup(fig) {
		var rows = fig.dataset.rows.split('/').map(function (r) { return r.trim().split(/\s+/) })
		var n = rows.length, home = {}, ids = []
		rows.forEach(function (row, r) {
			row.forEach(function (id, c) { home[id] = [c, n - 1 - r]; ids.push(id) })
		})
		var at = {}
		ids.forEach(function (id) { at[home[id]] = id })
		var corner = at[[0, 0]], right = at[[1, 0]], up = at[[0, 1]]
		var probe = fig.dataset.probe && home[fig.dataset.probe] ? fig.dataset.probe : at[[1, 1]] || corner
		var edges = []
		ids.forEach(function (id) {
			var p = home[id]
			if (at[[p[0] + 1, p[1]]]) edges.push([id, at[[p[0] + 1, p[1]]]])
			if (at[[p[0], p[1] + 1]]) edges.push([id, at[[p[0], p[1] + 1]]])
		})

		var svg = el('svg', { viewBox: '0 0 ' + SIZE + ' ' + SIZE, class: 'sym-svg', role: 'img' })
		for (var i = -R; i <= R; i++) {
			el('line', { x1: sx(i), y1: sy(R), x2: sx(i), y2: sy(-R), class: 'sym-gridline' }, svg)
			el('line', { x1: sx(-R), y1: sy(i), x2: sx(R), y2: sy(i), class: 'sym-gridline' }, svg)
			if (i) {
				el('text', { x: sx(i), y: sy(0) + 24, class: 'sym-tick', 'text-anchor': 'middle' }, svg).textContent = i < 0 ? '−' + -i : i
				el('text', { x: sx(0) - 12, y: sy(i) + 5, class: 'sym-tick', 'text-anchor': 'end' }, svg).textContent = i < 0 ? '−' + -i : i
			}
		}
		el('line', { x1: sx(-R), y1: sy(0), x2: sx(R), y2: sy(0), class: 'sym-axis' }, svg)
		el('line', { x1: sx(0), y1: sy(R), x2: sx(0), y2: sy(-R), class: 'sym-axis' }, svg)
		// where the lights started
		edges.forEach(function (e) {
			el('line', { x1: sx(home[e[0]][0]), y1: sy(home[e[0]][1]), x2: sx(home[e[1]][0]), y2: sy(home[e[1]][1]), class: 'sym-ghost-wire' }, svg)
		})
		ids.forEach(function (id) { el('circle', { cx: sx(home[id][0]), cy: sy(home[id][1]), r: 21, class: 'sym-ghost' }, svg) })
		var wires = edges.map(function (e) {
			var cls = 'sym-wire'
			if (e[0] === corner && e[1] === right) cls += ' sym-right'
			if (e[0] === corner && e[1] === up) cls += ' sym-up'
			return { e: e, line: el('line', { class: cls }, svg) }
		})
		// draw the two highlighted wires last so they sit on top
		wires.filter(function (w) { return /sym-(right|up)/.test(w.line.getAttribute('class')) }).forEach(function (w) { svg.appendChild(w.line) })
		var nodes = {}
		ids.forEach(function (id) {
			var g = el('g', { class: 'sym-node' + (id === corner ? ' sym-corner' : '') }, svg)
			el('circle', { r: 21 }, g)
			el('text', { 'text-anchor': 'middle', dy: '0.35em' }, g).textContent = id
			nodes[id] = g
		})
		fig.querySelector('.sym-plot').appendChild(svg)
		var readout = fig.querySelector('.sym-readout')
		var cur = {}
		ids.forEach(function (id) { cur[id] = home[id].slice() })

		function paint(pos) {
			ids.forEach(function (id) { nodes[id].setAttribute('transform', 'translate(' + sx(pos[id][0]) + ' ' + sy(pos[id][1]) + ')') })
			wires.forEach(function (w) {
				var a = pos[w.e[0]], b = pos[w.e[1]]
				w.line.setAttribute('x1', sx(a[0])); w.line.setAttribute('y1', sy(a[1]))
				w.line.setAttribute('x2', sx(b[0])); w.line.setAttribute('y2', sy(b[1]))
			})
		}
		var anim = 0
		function go(t) {
			var f = T[t], from = {}, to = {}
			ids.forEach(function (id) { from[id] = cur[id].slice(); to[id] = f(home[id][0], home[id][1]) })
			cancelAnimationFrame(anim)
			var start = performance.now(), dur = reduce ? 0 : 550
			;(function step(now) {
				var k = dur ? Math.min(1, (now - start) / dur) : 1
				var e = k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2
				ids.forEach(function (id) {
					cur[id] = [from[id][0] + (to[id][0] - from[id][0]) * e, from[id][1] + (to[id][1] - from[id][1]) * e]
				})
				paint(cur)
				if (k < 1) anim = requestAnimationFrame(step)
			})(start)
			var r = f(1, 0), u = f(0, 1), p = home[probe]
			readout.innerHTML =
				'<div><span class="sym-right-text">right (1, 0) → ' + fmt(r) + '</span>' +
				'<span class="sym-up-text">up (0, 1) → ' + fmt(u) + '</span></div>' +
				'<div><span>' + FORMULA[t] + ' turns light ' + probe + ':</span><span>' + fmt(p) + ' → ' + fmt(f(p[0], p[1])) + '</span></div>'
			svg.setAttribute('aria-label', 'Grid of lights after ' + FORMULA[t] + '. Light ' + corner + ' stays at the origin; light ' + probe + ' moves to ' + fmt(f(p[0], p[1])) + '.')
			fig.querySelectorAll('.sym-btn').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.t == t ? 'true' : 'false') })
		}
		fig.querySelectorAll('.sym-btn').forEach(function (b) {
			b.addEventListener('click', function () { go(+b.dataset.t) })
		})
		go(0)
	}
	function init() { document.querySelectorAll('.sym-figure').forEach(setup) }
	if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init)
	else init()
})()
