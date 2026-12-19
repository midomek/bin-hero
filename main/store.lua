-- Bin Hero: local save file (high scores, daily best, class boards, language).
-- On HTML5 Defold keeps this in the browser's storage; nothing leaves the device.

local M = {}

local function path()
	return sys.get_save_file("binhero", "save")
end

local function defaults()
	return {
		lang = "pl",
		best = 0,
		daily_date = "",
		daily_best = 0,
		class_code = "",
		nick = "",
		boards = {},
		mistakes = {},
		games = 0,
		levels = {},      -- level id -> best stars (0-3)
		tutorial_done = false,
		sound = true,
		large_text = false,
		bin_stats = {},
		class_stats = {}, -- class code -> totals for teacher mode (see add_class_stats)   -- bin -> { seen = n, ok = n } for the mastery %
		reduced_motion = nil, -- nil = not chosen yet: follow the browser setting
	}
end

function M.load()
	local ok, t = pcall(sys.load, path())
	local d = defaults()
	if ok and type(t) == "table" then
		for k, v in pairs(t) do d[k] = v end
	end
	return d
end

function M.save(t)
	pcall(sys.save, path(), t)
end

-- adds a result to the class board; keeps the best 20
function M.add_score(t, code, nick, score, mode, date)
	if code == "" or nick == "" then return false end
	t.boards[code] = t.boards[code] or {}
	local b = t.boards[code]
	b[#b + 1] = { nick = nick, score = score, mode = mode, date = date }
	table.sort(b, function(x, y) return x.score > y.score end)
	while #b > 20 do table.remove(b) end
	return true
end

-- adds one finished game to the class totals used by teacher mode
--   bins: bin -> { seen, ok } for this game; mistakes: list of item ids missed in this game
function M.add_class_stats(t, code, nick, correct, done, bins, mistakes, date)
	if code == "" then return end
	t.class_stats = t.class_stats or {}
	local c = t.class_stats[code] or { games = 0, correct = 0, done = 0, players = {}, mistakes = {}, bins = {} }
	t.class_stats[code] = c
	c.games = c.games + 1
	c.correct = c.correct + correct
	c.done = c.done + done
	c.last = date
	if nick ~= "" then c.players[nick] = (c.players[nick] or 0) + 1 end
	for _, id in ipairs(mistakes) do c.mistakes[id] = (c.mistakes[id] or 0) + 1 end
	for bin, st in pairs(bins) do
		c.bins[bin] = c.bins[bin] or { seen = 0, ok = 0 }
		c.bins[bin].seen = c.bins[bin].seen + st.seen
		c.bins[bin].ok = c.bins[bin].ok + st.ok
	end
end

return M
