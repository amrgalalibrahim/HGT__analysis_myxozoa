# Example for FLYWCH gene family
beast -threads 4 -seed 1234 beast2_xml/<file_name>.xml

# Check convergence (ESS > 200)
tracer <file_name>.log

# Generate consensus tree
treeannotator -burnin 10 -heights median <file_name>.trees <file_name>.tree