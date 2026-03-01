from sklearn.metrics.pairwise import cosine_similarity


class SimilarityEngine:

    def find_duplicates(self, embeddings, threshold=0.90):
        sim_matrix = cosine_similarity(embeddings)

        duplicates = []
        n = len(sim_matrix)

        for i in range(n):
            for j in range(i + 1, n):
                if sim_matrix[i][j] > threshold:
                    duplicates.append((i, j, float(sim_matrix[i][j])))

        return duplicates