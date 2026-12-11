-- AlterTable
ALTER TABLE "RedeemCode" ADD COLUMN "sent" BOOLEAN NOT NULL DEFAULT false;

-- Codes that existed before this migration were already announced (or are too old to announce)
UPDATE "RedeemCode" SET "sent" = true;
