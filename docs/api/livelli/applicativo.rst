Livello applicativo (Command)
=============================

Lettura della configurazione YAML, esecuzione degli esperimenti e registro delle esecuzioni.
Il comando unico è ``boss-bench`` (anche ``python -m boss_bench``): ``boss-bench run <esperimenti.yaml>``
esegue gli esperimenti di un file, ``boss-bench reproduce`` rigenera pesi, esperimenti e report.

.. automodule:: boss_bench.application
   :members:

Configurazione
--------------

.. automodule:: boss_bench.application.config
   :members: parse_experiments
   :no-index:

Comando unico
-------------

.. automodule:: boss_bench.application.cli
   :members:

Riproduzione
------------

.. automodule:: boss_bench.application.reproduce
   :members: DEFAULT_PLAN, RUN_LOG_NAME, download
   :no-index:
