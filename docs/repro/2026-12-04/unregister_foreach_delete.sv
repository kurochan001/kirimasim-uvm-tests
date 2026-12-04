// SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception

module unregister_foreach_delete;
  class entry;
    bit drop;

    function new(bit drop);
      this.drop = drop;
    endfunction
  endclass

  class registry;
    local entry entries[int unsigned];

    function new();
      entries[4] = new(1);
      entries[19] = new(0);
      entries[31] = new(1);
    endfunction

    function void prune(bit deferred);
      int unsigned removals[$];
      foreach (entries[key]) begin
        $display("UT: visit %0d present %0d", key, entries.exists(key));
        // Record any missing key before trying to use its handle.
        if (entries.exists(key) && entries[key].drop) begin
          if (deferred) removals.push_back(key);
          else entries.delete(key);
        end
      end
      foreach (removals[index]) entries.delete(removals[index]);
      $display("UT: kept %0d size %0d", entries.exists(19), entries.num());
    endfunction
  endclass

  initial begin
    automatic registry live = new;
    automatic registry deferred = new;
    $display("UT: delete during traversal");
    live.prune(0);
    $display("UT: collect keys before deletion");
    deferred.prune(1);
    $finish;
  end
endmodule
