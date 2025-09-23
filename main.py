
# Long Read Mapper Pseudocode (COMP519)


# STEP 1: Load the Reference - Aneesha
# --------------------------
def load_ref(path):
    
     # Start with empty string for reference sequence.
     seq = " "
     # Keep a list for contigs (name, offset, length).
     contigs = []
     # Open reference file.
     with open(path, 'r') as f:
          name = None
          offset = 0
          for line in f:
               line = line.strip()
               if not line:
                    continue
#   If line starts with ">", it is a contig header:
               if line.startswith('>'):
   #       Save the previous contig info.
                    if name is not None:
  #       Store contig name, reset offset.
                         contigs.append((name, offset, len(seq) - offset))
                    name = line[1:]
                    offset = len(seq)
#   Else:
# After loop, save the last contig.
               else:
           #       Add sequence data to reference string.
                    seq += line.upper()
               if name is not None:
          # Return full reference string and contig list.
                contigs.append((name, offset, len(seq) - offset))
     return seq, contigs    




# STEP 2: Build Index from Reference - Aneesha
# ----------------------------------
def build_index(ref_seq, k=10, w=5, max_occ=100):
# Make an empty dictionary (hash table).
   index = {}
   # For each position in the reference:
   for i in range(0, len(ref_seq) - (k + w)):
        # Get the k-mers in the window.
       window = [ref_seq[j:j+k] for j in range(i, i+w)]
        # Find the minimizer.
       minimizer = min(window)
        # Add position to minimizer's list in dictionary.
       if minimizer not in index:
           index[minimizer] = []

       index[minimizer].append(i)
   # prune
   for m in list(index.keys()):
#If any minimizer has too many positions,
#   keep only up to max allowed (remove repeats).
       if len(index[m]) > max_occ:
           index[m] = index[m][:max_occ]
   # Return the dictionary index.         
   return index    
    
    

# STEP 3: Read FASTQ File - Zhuo
# -----------------------
# Open FASTQ file.
# While not at end of file:
#   Read 4 lines:
#       Line 1 = read ID
#       Line 2 = read sequence
#       Line 3 = "+"
#       Line 4 = quality string
#   If no read ID, stop loop.
#   Return (read ID, sequence, quality) for each read.


# STEP 4: Dynamic Programming Alignment - Zhuo
# -------------------------------------
# Let n = read length, m = reference length.
# Make DP matrix (n+1 by m+1) with all zeros.
# Make backtrack matrix same size.
# Define scores: match = +2, mismatch = -1, gap = -2.
# For each row i in read:
#   For each column j in band (around diagonal):
#       Compute:
#           Diagonal = match/mismatch
#           Up = insertion
#           Left = deletion
#       Pick best score, save to DP.
#       Record which move was used (M, I, D).
# After filling DP:
#   Traceback from bottom-right to top-left.
#   Collect operations (M/I/D).
#   Reverse them to get alignment path.
#   Compress into CIGAR format (e.g., 10M1I5M).
# Return score and CIGAR string.


# STEP 5: Write SAM Output - Victoria
# ------------------------
# Open SAM output file.
# Write header:
#   @HD with version
#   @SQ lines with contig names and lengths
# For each read:
#   Extract minimizers from the read.
#   Look up positions in index.
#   Collect hits into list of seeds.
#   If no seeds:
#       Write unmapped record (FLAG=4).
#   Else:
#       Sort seed positions.
#       Pick cluster start.
#       Extract reference slice around cluster.
#       Run DP alignment with read and reference slice.
#       Get score and CIGAR string.
#       Write SAM line with:
#           QNAME = read ID
#           FLAG = 0 (mapped forward)
#           RNAME = contig name
#           POS = start position + 1
#           MAPQ = 60 (default toy value)
#           CIGAR = alignment result
#           SEQ = read sequence
#           QUAL = quality string


# STEP 6: Main Script - Aneesha
# -------------------
# Define file paths: reference, FASTQ, SAM output.
# Load reference sequence and contigs.
# Build reference index.
# Process all reads and write alignments.
# Optional: Print "done" at the end.
