export interface OrderRepo {
  save(order: { id: string }): Promise<void>;
}
