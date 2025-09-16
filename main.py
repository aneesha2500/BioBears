# ----------------------------------------------------
# STEP 1: Preprocessing - Build Reference Index
# ----------------------------------------------------
# k ← chosen k-mer length
# w ← chosen window size for minimizers

# Index ← empty hash table

# for each position i in ReferenceGenome:
   #  Window ← all k-mers from i to i+w
    # Minimizer ← lexicographically smallest k-mer in Window    # Sorting step
   #  Add (Minimizer, position i) to Index[Minimizer]           # Hashing

# ----------------------------------------------------
# STEP 2: Process Reads
# ----------------------------------------------------
# for each Read in Reads:
#     CandidateRegions ← empty list

    # Extract seeds from read
  #   for each window in Read:
  #       Minimizer ← lexicographically smallest k-mer in window  # Sorting step
   #      Positions ← Index[Minimizer]                            # Hash table lookup
   #      Append Positions to CandidateRegions

    # Sort candidate regions by genome position (clustering nearby hits)
  #   SortedCandidates ← sort(CandidateRegions)    # Sorting step

    # Cluster nearby positions into candidate alignment regions
    # Clusters ← group SortedCandidates by proximity

# ----------------------------------------------------
# STEP 3: Candidate Evaluation
# ----------------------------------------------------
 #    Scores ← empty list
 #    for each Cluster in Clusters:
  #       Region ← extract ReferenceGenome around Cluster
   #      Score ← banded_dynamic_programming(Read, Region)   # DP alignment
  #       Append (Cluster, Score) to Scores

    # Sort scores to find best matches
   #  BestMatches ← top_k(Scores, k=1..N)   # Sorting/Selection

# ----------------------------------------------------
# STEP 4: Output
# ----------------------------------------------------
    # for each BestMatch in BestMatches:
      #   Write alignment in SAM format

# ----------------------------------------------------
# STEP 5: Parallelization
# ----------------------------------------------------
# Distribute Reads across multiple threads/cores for speed.
