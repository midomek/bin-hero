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
		bin_stats = {},   -- bin -> { seen = n, ok = n } for the mastery %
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

return M
