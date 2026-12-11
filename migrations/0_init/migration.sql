-- CreateEnum
CREATE TYPE "CodeStatus" AS ENUM ('OK', 'NOT_OK');

-- CreateEnum
CREATE TYPE "Game" AS ENUM ('genshin', 'hkrpg', 'honkai3rd', 'nap', 'tot', 'hyg');

-- CreateTable
CREATE TABLE "RedeemCode" (
    "id" SERIAL NOT NULL,
    "code" TEXT NOT NULL,
    "status" "CodeStatus" NOT NULL,
    "game" "Game" NOT NULL,
    "rewards" TEXT NOT NULL DEFAULT '',

    CONSTRAINT "RedeemCode_pkey" PRIMARY KEY ("id")
);

-- CreateIndex
CREATE UNIQUE INDEX "RedeemCode_code_game_key" ON "RedeemCode"("code", "game");

