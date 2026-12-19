-- Bin Hero: "juice" effects built from GUI nodes: particle bursts, confetti, punch-scale text.
-- Every effect checks `reduced` (the reduced-motion setting) and becomes small and calm when it is on.
-- Particles are plain box nodes animated with gui.animate and deleted when their animation ends,
-- so nothing has to be updated by hand every frame.

local icons = require "main.icons"

local M = {}
local C = icons.color

local function delete(_, node) gui.delete_node(node) end

-- live particle count, so a long combo can never flood the GUI node budget
M.live = 0
local MAX_LIVE = 260

local function particle(parent, x, y, size, col, round)
	if M.live >= MAX_LIVE then return nil end
	local n
	n = gui.new_box_node(vmath.vector3(x, y, 0), vmath.vector3(size, size, 0))
	gui.set_texture(n, "ui")
	if round == "sparkle" then
		gui.set_size(n, vmath.vector3(size * 1.6, size * 1.6, 0))
		gui.play_flipbook(n, "sparkle")
	else
		gui.play_flipbook(n, round and "circle" or "rr8")
	end
	gui.set_color(n, C(col))
	gui.set_parent(n, parent)
	M.live = M.live + 1
	return n
end

local function finish(_, node)
	M.live = M.live - 1
	gui.delete_node(node)
end

-- a burst of squares and dots flying up and out of a point (for example the mouth of a bin)
function M.burst(parent, x, y, colors, count, reduced)
	if reduced then count = math.min(count, 5) end
	for i = 1, count do
		local col = colors[(i - 1) % #colors + 1]
		local size = math.random(8, 18)
		local n = particle(parent, x + math.random(-30, 30), y, size, col, (i % 4 == 0) and "sparkle" or (i % 3 == 0))
		if not n then return end
		local ang = math.rad(math.random(20, 160))
		local dist = reduced and math.random(20, 50) or math.random(80, 210)
		local tx, ty = x + math.cos(ang) * dist, y + math.sin(ang) * dist
		local dur = reduced and 0.35 or (0.45 + math.random() * 0.35)
		gui.animate(n, "position", vmath.vector3(tx, ty, 0), gui.EASING_OUTCUBIC, dur)
		if not reduced then
			gui.set_euler(n, vmath.vector3(0, 0, math.random(0, 90)))
			gui.animate(n, "euler.z", math.random(-360, 360), gui.EASING_LINEAR, dur)
		end
		local c = C(col)
		gui.animate(n, "color", vmath.vector4(c.x, c.y, c.z, 0), gui.EASING_INQUAD, dur, 0, finish)
		gui.animate(n, "scale", vmath.vector3(0.3, 0.3, 1), gui.EASING_INQUAD, dur)
	end
end

-- confetti that rains down over the whole screen (level clear, big combos)
function M.confetti(parent, w, h, count, reduced)
	if reduced then return end
	local cols = { "1f5fbf", "f2c230", "1e8a46", "7a4a24", "c62e2e", "ffffff", "ff8a65" }
	for i = 1, count do
		local x = math.random(0, w)
		local n = particle(parent, x, h + math.random(10, 200), math.random(10, 18), cols[i % #cols + 1], false)
		if not n then return end
		gui.set_size(n, vmath.vector3(math.random(8, 14), math.random(14, 24), 0))
		local dur = 1.4 + math.random() * 1.2
		local delay = math.random() * 0.5
		gui.animate(n, "position", vmath.vector3(x + math.random(-120, 120), -40, 0), gui.EASING_INSINE, dur, delay, finish)
		gui.animate(n, "euler.z", math.random(-720, 720), gui.EASING_LINEAR, dur, delay)
	end
end

-- big text that punches in, holds, then floats away (combo, "trap avoided")
function M.punch_text(node, reduced, hold)
	hold = hold or 0.5
	local c = gui.get_color(node)
	if reduced then
		gui.animate(node, "color", vmath.vector4(c.x, c.y, c.z, 0), gui.EASING_INQUAD, 0.4, hold + 0.3, delete)
		return
	end
	local s = gui.get_scale(node)
	gui.set_scale(node, s * 0.2)
	gui.animate(node, "scale", s, gui.EASING_OUTBACK, 0.3)
	local p = gui.get_position(node)
	gui.animate(node, "position.y", p.y + 70, gui.EASING_INQUAD, 0.5, 0.3 + hold)
	gui.animate(node, "color", vmath.vector4(c.x, c.y, c.z, 0), gui.EASING_INQUAD, 0.5, 0.3 + hold, delete)
end

-- a short wobble of a node around its z axis (bins when they swallow an item)
function M.wobble(node, reduced, amount)
	if reduced then
		gui.animate(node, "scale", vmath.vector3(1.06, 1.06, 1), gui.EASING_OUTQUAD, 0.08, 0, nil, gui.PLAYBACK_ONCE_PINGPONG)
		return
	end
	amount = amount or 8
	gui.cancel_animations(node, "euler.z")
	gui.set_euler(node, vmath.vector3(0, 0, amount))
	gui.animate(node, "euler.z", 0, gui.EASING_OUTELASTIC, 0.6)
	gui.animate(node, "scale", vmath.vector3(1.14, 1.14, 1), gui.EASING_OUTQUAD, 0.09, 0, nil, gui.PLAYBACK_ONCE_PINGPONG)
end

-- an expanding ring of light from a point (a bin swallowing an item)
function M.ring(parent, x, y, col, reduced)
	local c = C(col)
	local n = gui.new_box_node(vmath.vector3(x, y, 0), vmath.vector3(60, 60, 0))
	gui.set_texture(n, "ui")
	gui.play_flipbook(n, "ring")
	gui.set_color(n, vmath.vector4(c.x, c.y, c.z, 0.9))
	gui.set_parent(n, parent)
	local g = gui.new_box_node(vmath.vector3(x, y, 0), vmath.vector3(160, 160, 0))
	gui.set_texture(g, "ui")
	gui.play_flipbook(g, "glow")
	gui.set_color(g, vmath.vector4(1, 1, 1, 0.8))
	gui.set_parent(g, parent)
	local size = reduced and 120 or 220
	gui.animate(n, "size", vmath.vector3(size, size, 0), gui.EASING_OUTCUBIC, 0.4)
	gui.animate(n, "color.w", 0, gui.EASING_INQUAD, 0.4, 0, delete)
	gui.animate(g, "color.w", 0, gui.EASING_OUTQUAD, 0.35, 0, delete)
end

-- full-screen flash (used instead of the screen shake when reduced motion is on)
function M.flash(parent, w, h, col)
	local n = gui.new_box_node(vmath.vector3(w / 2, h / 2, 0), vmath.vector3(w, h, 0))
	gui.set_color(n, C(col))
	gui.set_parent(n, parent)
	local c = C(col)
	gui.animate(n, "color", vmath.vector4(c.x, c.y, c.z, 0), gui.EASING_OUTQUAD, 0.4, 0, delete)
end

return M
