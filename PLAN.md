START

INPUT amount as text
CONVERT amount to float

IF amount <= 0 THEN
    PRINT "Invalid amount"

ELSE IF amount <= 1000 THEN
    SET fee = amount * 0.01
    SET total = amount + fee
    PRINT "Transfer amount: GH₵", amount
    PRINT "Transaction fee: GH₵", fee
    PRINT "Total amount: GH₵", total

ELSE
    SET fee = amount * 0.015
    SET total = amount + fee
    PRINT "Transfer amount: GH₵", amount
    PRINT "Transaction fee: GH₵", fee
    PRINT "Total amount: GH₵", total
ENDIF

STOP