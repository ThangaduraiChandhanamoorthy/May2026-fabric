[StagingDefinition = [Kind = "FastCopy"]]
section Section1;
[DataDestinations = {[Definition = [Kind = "Reference", QueryName = "population_2026_DataDestination", IsNewTarget = true], Settings = [Kind = "Automatic", TypeSettings = [Kind = "Table"]]]}]
shared population_2026 = let
  Source = Lakehouse.Contents(null),
  Navigation = Source{[workspaceId = "97b6ba51-8fb9-4a53-9ce9-46cbb87c0047"]}[Data],
  #"Navigation 1" = Navigation{[lakehouseId = "86d7c885-dc84-4bd7-b561-73f70891ebbd"]}[Data],
  #"Navigation 2" = #"Navigation 1"{[Id = "population_2026", ItemKind = "Table"]}[Data],
  #"Removed columns" = Table.RemoveColumns(#"Navigation 2", {"AA"}),
  #"Added rank column" = Table.AddRankColumn(#"Removed columns", "Rank", {{"180", Order.Descending}}),
  #"Duplicated column" = Table.DuplicateColumn(#"Added rank column", "Rank", "Rank - Copy")
in
  #"Duplicated column";
shared population_2026_DataDestination = let
  Pattern = Lakehouse.Contents([CreateNavigationProperties = false, EnableFolding = false, HierarchicalNavigation = null, EnableVorder = true, OutputMetadataRefresh = true]),
  Navigation_1 = Pattern{[workspaceId = "97b6ba51-8fb9-4a53-9ce9-46cbb87c0047"]}[Data],
  Navigation_2 = Navigation_1{[lakehouseId = "1709c7a2-5089-4f8c-a9fb-c80cedda394d"]}[Data],
  TableNavigation = Navigation_2{[Id = "population_2026", ItemKind = "Table"]}?[Data]?
in
  TableNavigation;
