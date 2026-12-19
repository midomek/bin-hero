-- Bin Hero: small deterministic random generator (Park-Miller "minimal standard").
-- The same seed gives the same item sequence on every device, which makes the daily
-- challenge fair: everybody in a class gets the same items on the same day.
-- All arithmetic stays below 2^53, so it is exact in Lua doubles on every platform.

local M = {}
M.__index = M

local MOD = 2147483647
local MUL = 16807

function M.new(seed)
	local s = math.floor(seed) % MOD
	if s <= 0 then s = s + MOD - 1 end
	local r = setmetatable({ s = s }, M)
	-- warm up
	for _ = 1, 5 do r:next() end
	return r
end

-- returns a float in [0, 1)
function M:next()
	self.s = (self.s * MUL) % MOD
	return (self.s - 1) / (MOD - 1)
end

-- returns an integer in [a, b]
function M:int(a, b)
	return a + math.floor(self:next() * (b - a + 1))
end

-- seed for a calendar day, e.g. 2026-12-19 -> 20261219
function M.day_seed(t)
	return t.year * 10000 + t.month * 100 + t.day
end

return M
