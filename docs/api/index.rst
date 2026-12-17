BOSS bench: documentazione del codice
=====================================

Banco di prova riproducibile che misura quanto peggiora una rete di rilevamento di oggetti con
pioggia, nebbia, buio, controluce, sfocatura da movimento, rumore e compressione JPEG.

Il codice è organizzato in quattro livelli, con dipendenze in una sola direzione
(dall'alto verso il basso): applicativo, dominio, dati, uscita. Il formato comune
``boss.perception/0.1`` è descritto nel pacchetto ``schema``.

.. toctree::
   :maxdepth: 2
   :caption: Livelli

   livelli/schema
   livelli/dati
   livelli/dominio
   livelli/applicativo
   livelli/uscita
