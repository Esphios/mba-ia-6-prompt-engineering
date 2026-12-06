"""Controlled lexical retrieval experiment with synthetic expansion fixtures.

No LLM, embeddings, BM25 or external corpus. This demonstrates the effect
of expansion on ranking, not a reproduction of Query2doc, HyDE or ITER-RETGEN.
"""
from collections import Counter
import re
import unittest

CORPUS = {
    'billing': 'fatura cobrança pagamento boleto vencimento segunda via',
    'login': 'conta senha autenticação recuperação acesso',
    'security': 'token acesso autorização autenticação segurança',
}


def terms(text):
    return Counter(re.findall(r'\w+', text.casefold()))


def retrieve(query, corpus, k=1):
    """Rank by shared term counts; deterministic ID tie-break."""
    if not isinstance(k, int) or isinstance(k, bool) or k < 1:
        raise ValueError('k must be a positive integer')
    q = terms(query)
    scores = [(sum((q & terms(text)).values()), doc_id)
              for doc_id, text in corpus.items()]
    return [doc_id for score, doc_id in sorted(scores, key=lambda x: (-x[0], x[1]))[:k]
            if score > 0]


def recall_at_k(ranked, relevant):
    if not relevant:
        raise ValueError('Recall requires a nonempty relevance reference')
    return len(set(ranked) & set(relevant)) / len(relevant)


def compare(query, expansion, relevant, k=1):
    baseline = retrieve(query, CORPUS, k)
    expanded = retrieve(f'{query} {expansion}', CORPUS, k)
    return {
        'baseline': baseline,
        'expanded': expanded,
        'baseline_recall': recall_at_k(baseline, relevant),
        'expanded_recall': recall_at_k(expanded, relevant),
    }


class TestRetrieval(unittest.TestCase):
    def test_relevant_expansion_recovers_missing_vocabulary(self):
        result = compare('como obter duplicata', 'fatura boleto segunda via', {'billing'})
        self.assertEqual(result['baseline_recall'], 0)
        self.assertEqual(result['expanded_recall'], 1)

    def test_drift_can_reduce_recall(self):
        result = compare('fatura', 'senha recuperação acesso autenticação', {'billing'})
        self.assertEqual(result['baseline_recall'], 1)
        self.assertEqual(result['expanded_recall'], 0)

    def test_no_overlap_does_not_invent_retrieval(self):
        self.assertEqual(retrieve('astronomia', CORPUS), [])

    def test_empty_relevance_rejected(self):
        with self.assertRaises(ValueError):
            recall_at_k([], set())

    def test_invalid_k_rejected(self):
        with self.assertRaises(ValueError):
            retrieve('fatura', CORPUS, 0)


if __name__ == '__main__':
    print('Useful expansion:', compare('como obter duplicata', 'fatura boleto segunda via', {'billing'}))
    print('Query drift:', compare('fatura', 'senha recuperação acesso autenticação', {'billing'}))
    unittest.main(argv=[__file__], verbosity=2)
