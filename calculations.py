import index

for jogo in wishlist:
    # Chama a função correta baseada na loja definida
    scrapers[jogo.source_store](jogo)