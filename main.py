import pandas as pd

train = pd.read_parquet("train-dset.parquet")
test = pd.read_parquet("test-dset-small.parquet")

submission_df = (
    test
    .sort_values(["query_id", "item_query_click_conv"], ascending=[True, False])
    [["query_id", "item_id"]]
)

submission_df.to_csv("solution.csv", index=False,
                     header=["query_id", "item_id"])
