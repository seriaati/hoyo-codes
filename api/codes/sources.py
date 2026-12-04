from __future__ import annotations

from enum import StrEnum
from typing import TYPE_CHECKING, Final

from genshin import Game

if TYPE_CHECKING:
    from collections.abc import Mapping


class CodeSource(StrEnum):
    GAMESRADAR = "gamesradar"
    POCKETTACTICS = "pockettactics"
    PRYDWEN = "prydwen"
    GAMERANT = "gamerant"
    TRYHARD_GUIDES = "tryhardguides"
    HSR_FANDOM = "hsr_fandom"
    GI_FANDOM = "gi_fandom"
    ZZZ_FANDOM = "zzz_fandom"
    HOYOLAB = "hoyolab"


CODE_URLS: Final[Mapping[Game, dict[CodeSource, str]]] = {
    Game.GENSHIN: {
        CodeSource.GAMESRADAR: "https://www.gamesradar.com/genshin-impact-codes-redeem/",
        CodeSource.POCKETTACTICS: "https://www.pockettactics.com/genshin-impact/codes",
        CodeSource.GI_FANDOM: "https://genshin-impact.fandom.com/api.php?action=query&prop=revisions&titles=Promotional_Code&rvprop=content&rvslots=main&format=json",
        CodeSource.HOYOLAB: "https://bbs-api-os.hoyolab.com/community/painter/wapi/circle/channel/guide/material?game_id=2",
    },
    Game.STARRAIL: {
        CodeSource.GAMESRADAR: "https://www.gamesradar.com/honkai-star-rail-codes-redeem/",
        CodeSource.POCKETTACTICS: "https://www.pockettactics.com/honkai-star-rail/codes",
        CodeSource.PRYDWEN: "https://www.prydwen.gg/star-rail/",
        CodeSource.HSR_FANDOM: "https://honkai-star-rail.fandom.com/api.php?action=query&prop=revisions&titles=Redemption_Code&rvprop=content&rvslots=main&format=json",
        CodeSource.HOYOLAB: "https://bbs-api-os.hoyolab.com/community/painter/wapi/circle/channel/guide/material?game_id=6",
    },
    Game.ZZZ: {
        CodeSource.GAMESRADAR: "https://www.gamesradar.com/games/action-rpg/zenless-zone-zero-codes/",
        CodeSource.POCKETTACTICS: "https://www.pockettactics.com/zenless-zone-zero/codes",
        CodeSource.ZZZ_FANDOM: "https://zenless-zone-zero.fandom.com/api.php?action=query&prop=revisions&titles=Redemption_Code&rvprop=content&rvslots=main&format=json",
        CodeSource.HOYOLAB: "https://bbs-api-os.hoyolab.com/community/painter/wapi/circle/channel/guide/material?game_id=8",
    },
    Game.PETIT_PLANET: {
        # TODO: Add CodeSource.GAMESRADAR once GamesRadar publishes a Petit Planet codes article
        CodeSource.POCKETTACTICS: "https://www.pockettactics.com/petit-planet/codes",
        CodeSource.GAMERANT: "https://gamerant.com/petit-planet-redeem-codes-redemption-voucher/",
        CodeSource.HOYOLAB: "https://bbs-api-os.hoyolab.com/community/painter/wapi/circle/channel/guide/material?game_id=10",
    },
}
